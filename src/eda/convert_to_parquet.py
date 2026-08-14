"""Step 0: 원본 CSV를 parquet으로 스트리밍 변환한다.

왜 변환하는가
    train_numeric.csv 는 970컬럼 x 100만행 규모여서 pandas로 통째로 읽으면 8GB 이상이
    필요하지만, 현재 가용 RAM은 3GB 수준이다. parquet은 컬럼 단위로 필요한 컬럼만
    읽을 수 있으므로 "Id와 Response만" 같은 부분 로딩이 가능해진다.

어떻게 변환하는가
    pyarrow.csv.open_csv 로 블록 단위 스트리밍 -> 배치를 row group 크기만큼 모아
    ParquetWriter 로 순차 기록한다. 전체를 메모리에 올리지 않는다.

같은 패스에서 함께 수집하는 것 (전체 파일을 다시 읽는 비용을 피하기 위함)
    - 행 수
    - 컬럼별 null 개수  -> Step 2(결측치 분석) 입력
    - Id 배열           -> Step 1(Id 정합성) 입력
    - Response          -> Step 3(Response 분석) 입력

사용법 (프로젝트 루트에서)
    uv run python src/eda/convert_to_parquet.py            # 아직 없는 것만 변환
    uv run python src/eda/convert_to_parquet.py --force    # 이미 있어도 다시 변환
    uv run python src/eda/convert_to_parquet.py --only train_numeric
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
import pyarrow as pa
import pyarrow.csv as pacsv
import pyarrow.parquet as pq

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from eda.common import (
    FILE_SPECS,
    ID_COL,
    INTERIM_DIR,
    TARGET_COL,
    FileSpec,
    build_column_types,
    ensure_dirs,
    read_header,
)

# CSV 텍스트를 몇 바이트 단위로 끊어 읽을지. RAM 여유가 크지 않으므로 작게 잡는다.
BLOCK_SIZE = 16 * 1024 * 1024


def log(msg: str) -> None:
    print(msg, flush=True)


def convert(spec: FileSpec, force: bool) -> dict:
    if spec.parquet_path.exists() and not force:
        log(f"[{spec.stem}] SKIP (parquet already exists)")
        return {"stem": spec.stem, "skipped": True}

    columns = read_header(spec.csv_path)
    column_types = build_column_types(columns, spec.feature_type)

    read_options = pacsv.ReadOptions(block_size=BLOCK_SIZE)
    convert_options = pacsv.ConvertOptions(
        column_types=column_types,
        # 범주형 컬럼의 빈 문자열을 null로 취급해야 결측 분석이 올바르게 된다.
        strings_can_be_null=True,
    )

    null_counts = np.zeros(len(columns), dtype=np.int64)
    id_chunks: list[np.ndarray] = []
    response_chunks: list[np.ndarray] = []
    n_rows = 0
    started = time.time()

    tmp_path = spec.parquet_path.with_suffix(".parquet.tmp")
    reader = pacsv.open_csv(
        spec.csv_path,
        read_options=read_options,
        convert_options=convert_options,
    )
    schema = reader.schema
    writer = pq.ParquetWriter(tmp_path, schema, compression="snappy")

    pending: list[pa.RecordBatch] = []
    pending_rows = 0
    next_log_at = 100_000

    try:
        for batch in reader:
            # --- 같은 패스에서 통계 수집 ---
            for i, col in enumerate(batch.columns):
                null_counts[i] += col.null_count
            if ID_COL in batch.schema.names:
                id_chunks.append(batch.column(ID_COL).to_numpy(zero_copy_only=False))
            if TARGET_COL in batch.schema.names:
                response_chunks.append(
                    batch.column(TARGET_COL).to_numpy(zero_copy_only=False)
                )

            n_rows += batch.num_rows
            pending.append(batch)
            pending_rows += batch.num_rows

            # --- row group 크기만큼 모이면 기록 후 메모리 해제 ---
            if pending_rows >= spec.row_group_rows:
                writer.write_table(pa.Table.from_batches(pending, schema=schema))
                pending = []
                pending_rows = 0

            if n_rows >= next_log_at:
                elapsed = time.time() - started
                log(f"[{spec.stem}] {n_rows:,} rows  ({elapsed:,.0f}s)")
                next_log_at += 100_000

        if pending:
            writer.write_table(pa.Table.from_batches(pending, schema=schema))
    finally:
        writer.close()

    tmp_path.replace(spec.parquet_path)

    # --- 수집한 통계를 interim에 저장 ---
    np.save(INTERIM_DIR / f"{spec.stem}_null_counts.npy", null_counts)
    (INTERIM_DIR / f"{spec.stem}_columns.json").write_text(
        json.dumps(columns, ensure_ascii=False), encoding="utf-8"
    )
    if id_chunks:
        np.save(INTERIM_DIR / f"{spec.stem}_ids.npy", np.concatenate(id_chunks))
    if response_chunks:
        np.save(
            INTERIM_DIR / f"{spec.stem}_response.npy", np.concatenate(response_chunks)
        )

    elapsed = time.time() - started
    size_mb = spec.parquet_path.stat().st_size / 1024**2
    csv_mb = spec.csv_path.stat().st_size / 1024**2
    summary = {
        "stem": spec.stem,
        "feature_type": spec.feature_type,
        "n_rows": n_rows,
        "n_columns": len(columns),
        "csv_mb": round(csv_mb, 1),
        "parquet_mb": round(size_mb, 1),
        "compression_ratio": round(csv_mb / size_mb, 2) if size_mb else None,
        "elapsed_sec": round(elapsed, 1),
        "skipped": False,
    }
    log(f"[{spec.stem}] DONE {json.dumps(summary, ensure_ascii=False)}")
    return summary


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--only", nargs="*", default=None)
    args = parser.parse_args()

    ensure_dirs()
    specs = FILE_SPECS
    if args.only:
        specs = [s for s in FILE_SPECS if s.stem in set(args.only)]
        if not specs:
            raise SystemExit(f"no matching file spec for {args.only}")

    summaries = []
    for spec in specs:
        if not spec.csv_path.exists():
            log(f"[{spec.stem}] ERROR: missing {spec.csv_path}")
            continue
        summaries.append(convert(spec, force=args.force))

    out = INTERIM_DIR / "convert_summary.json"
    existing = {}
    if out.exists():
        existing = {d["stem"]: d for d in json.loads(out.read_text(encoding="utf-8"))}
    for s in summaries:
        if not s.get("skipped"):
            existing[s["stem"]] = s
    out.write_text(
        json.dumps(list(existing.values()), indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    log(f"ALL DONE -> {out}")


if __name__ == "__main__":
    main()
