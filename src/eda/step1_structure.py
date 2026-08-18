"""Step 1: 데이터 구조 확인 (Issue #2 - task: 데이터 구조 확인)

확인 항목과 그 이유
    1) 행 수 / 파일 크기
    2) Id 정합성
       - 3개 train 파일의 Id가 같은 집합/같은 순서인가?
         -> 같지 않으면 파일을 Id로 join해야 하고, 같으면 위치 기준으로 붙일 수 있어
            메모리 비용이 크게 달라진다.
       - train Id 와 test Id 가 겹치는가?
       - Id 가 연속 정수인가, 아니면 구멍이 있는가?
    3) train/test 의 Id 구간 분포
       -> test 가 특정 Id 구간에 몰려 있으면 시간 기준 holdout 이고,
          Id 전 구간에 섞여 있으면 무작위 분할이다.
          이 차이가 Step 4~5(시간 분석/leakage)의 validation 설계를 결정한다.
    4) 컬럼명 파싱 -> (line, station, kind) 메타데이터
       -> 4,000여 개 컬럼을 개별로 보는 것은 불가능하다. station 단위로 접어야
          "어느 설비가 문제인가" 라는 의사결정 단위가 만들어진다.

산출물
    DATA/interim/column_metadata.csv
    DATA/interim/station_summary.csv
    reports/step1_data_structure.md

사용법 (프로젝트 루트에서)
    uv run python src/eda/step1_structure.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.csv as pacsv

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from eda.common import (
    ID_COL,
    INTERIM_DIR,
    RAW_DIR,
    REPORTS_DIR,
    ensure_dirs,
    parse_column,
)

TRAIN_STEMS = ["train_numeric", "train_date", "train_categorical"]
TEST_STEMS = ["test_date"]

# 컬럼명에서 파싱한 kind 값을 파일 종류별 라벨로 바꾼다.
# numeric 과 categorical 은 둘 다 접미사가 F 라서 컬럼명만으로는 구분되지 않고,
# 어느 파일에 들어 있는지로만 구분된다.
SOURCE_LABEL = {
    "train_numeric": "numeric",
    "train_date": "date",
    "train_categorical": "categorical",
}


def df_to_md(df: pd.DataFrame, max_rows: int | None = None) -> str:
    """의존성 추가 없이 DataFrame을 markdown 표로 변환한다."""
    shown = df if max_rows is None else df.head(max_rows)
    cols = [str(c) for c in shown.columns]
    lines = ["| " + " | ".join(cols) + " |", "|" + "|".join(["---"] * len(cols)) + "|"]
    for row in shown.itertuples(index=False):
        cells = []
        for v in row:
            if isinstance(v, float):
                cells.append(f"{v:,.4g}")
            elif isinstance(v, (int, np.integer)):
                cells.append(f"{int(v):,}")
            else:
                cells.append(str(v))
        lines.append("| " + " | ".join(cells) + " |")
    if max_rows is not None and len(df) > max_rows:
        lines.append(f"| ... ({len(df) - max_rows} rows omitted) |" + "|" * (len(cols) - 1))
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# 1) 컬럼 메타데이터
# ---------------------------------------------------------------------------
def build_column_metadata() -> pd.DataFrame:
    rows = []
    unparsed = []
    for stem, label in SOURCE_LABEL.items():
        columns = json.loads(
            (INTERIM_DIR / f"{stem}_columns.json").read_text(encoding="utf-8")
        )
        for pos, name in enumerate(columns):
            parsed = parse_column(name)
            if parsed is None:
                unparsed.append({"source": label, "name": name, "position": pos})
                continue
            rows.append(
                {
                    "source": label,
                    "name": name,
                    "line": parsed.line,
                    "station": parsed.station,
                    "kind": parsed.kind,
                    "col_index": parsed.index,
                    "position": pos,
                }
            )
    meta = pd.DataFrame(rows)
    meta.attrs["unparsed"] = pd.DataFrame(unparsed)
    return meta


def build_station_summary(meta: pd.DataFrame) -> pd.DataFrame:
    pivot = (
        meta.pivot_table(
            index=["line", "station"],
            columns="source",
            values="name",
            aggfunc="count",
            fill_value=0,
        )
        .astype(int)
        .reset_index()
    )
    for col in ("numeric", "date", "categorical"):
        if col not in pivot.columns:
            pivot[col] = 0
    idx = meta.groupby(["line", "station"])["col_index"].agg(["min", "max"])
    pivot = pivot.merge(
        idx.rename(columns={"min": "col_index_min", "max": "col_index_max"}),
        on=["line", "station"],
        how="left",
    )
    pivot["total"] = pivot["numeric"] + pivot["date"] + pivot["categorical"]
    return pivot[
        [
            "line",
            "station",
            "numeric",
            "date",
            "categorical",
            "total",
            "col_index_min",
            "col_index_max",
        ]
    ].sort_values(["line", "station"])


# ---------------------------------------------------------------------------
# 2) Id 정합성
# ---------------------------------------------------------------------------
def load_ids() -> dict[str, np.ndarray]:
    ids = {}
    for stem in TRAIN_STEMS + TEST_STEMS:
        p = INTERIM_DIR / f"{stem}_ids.npy"
        if p.exists():
            ids[stem] = np.load(p)
    return ids


def load_submission_ids() -> np.ndarray:
    table = pacsv.read_csv(RAW_DIR / "sample_submission.csv")
    return table.column(ID_COL).to_numpy(zero_copy_only=False)


def check_id_consistency(ids: dict[str, np.ndarray], sub_ids: np.ndarray) -> dict:
    base = ids["train_numeric"]
    out: dict = {
        "train_rows": int(base.size),
        "train_file_ids_identical_order": {
            stem: bool(np.array_equal(base, ids[stem]))
            for stem in TRAIN_STEMS
            if stem in ids
        },
        "train_id_monotonic_increasing": bool(np.all(np.diff(base) > 0)),
        "train_id_min": int(base.min()),
        "train_id_max": int(base.max()),
        "train_id_unique": int(np.unique(base).size) == int(base.size),
    }

    test = ids.get("test_date")
    if test is not None:
        out.update(
            {
                "test_rows": int(test.size),
                "test_id_monotonic_increasing": bool(np.all(np.diff(test) > 0)),
                "test_id_min": int(test.min()),
                "test_id_max": int(test.max()),
                "train_test_id_overlap": int(np.intersect1d(base, test).size),
                "test_ids_match_sample_submission": bool(
                    np.array_equal(np.sort(test), np.sort(sub_ids))
                ),
            }
        )
        union = np.union1d(base, test)
        lo, hi = int(union.min()), int(union.max())
        out.update(
            {
                "union_rows": int(union.size),
                "union_id_min": lo,
                "union_id_max": hi,
                "union_is_contiguous": int(union.size) == hi - lo + 1,
                "missing_ids_in_range": hi - lo + 1 - int(union.size),
            }
        )
    return out


def id_bin_distribution(
    train_ids: np.ndarray, test_ids: np.ndarray, n_bins: int = 10
) -> pd.DataFrame:
    """Id 구간별 train/test 개수.

    test 가 특정 구간에 몰려 있으면 시간 기준 holdout,
    전 구간에 고르게 섞여 있으면 무작위 분할이라는 뜻이다.
    """
    lo = min(train_ids.min(), test_ids.min())
    hi = max(train_ids.max(), test_ids.max())
    edges = np.linspace(lo, hi + 1, n_bins + 1)
    tr, _ = np.histogram(train_ids, bins=edges)
    te, _ = np.histogram(test_ids, bins=edges)
    return pd.DataFrame(
        {
            "id_from": edges[:-1].astype(np.int64),
            "id_to": (edges[1:] - 1).astype(np.int64),
            "train": tr,
            "test": te,
            "test_ratio": np.where((tr + te) > 0, te / np.maximum(tr + te, 1), np.nan),
        }
    )


# ---------------------------------------------------------------------------
# 3) 리포트
# ---------------------------------------------------------------------------
def build_report(
    convert_summary: list[dict],
    meta: pd.DataFrame,
    station: pd.DataFrame,
    idchk: dict,
    idbins: pd.DataFrame,
) -> str:
    unparsed: pd.DataFrame = meta.attrs["unparsed"]
    conv = pd.DataFrame(convert_summary)[
        ["stem", "feature_type", "n_rows", "n_columns", "csv_mb", "parquet_mb", "compression_ratio"]
    ]

    line_summary = (
        station.groupby("line")
        .agg(
            stations=("station", "nunique"),
            station_min=("station", "min"),
            station_max=("station", "max"),
            numeric=("numeric", "sum"),
            date=("date", "sum"),
            categorical=("categorical", "sum"),
            total=("total", "sum"),
        )
        .reset_index()
    )

    only_date = station[(station["numeric"] == 0) & (station["categorical"] == 0)]
    no_numeric = station[station["numeric"] == 0]
    no_date = station[station["date"] == 0]
    no_categorical = station[station["categorical"] == 0]

    parts: list[str] = []
    parts.append("# Step 1. 데이터 구조 확인\n")
    parts.append(
        "Issue #2 / task: `데이터 구조 확인`\n\n"
        "이 문서는 `src/eda/convert_to_parquet.py` 와 `src/eda/step1_structure.py` 의 "
        "실행 결과만을 근거로 작성되었다. 확인된 사실과, 아직 검증되지 않은 추론을 "
        "명시적으로 구분해서 적었다.\n"
    )

    # ---- 확인된 사실 요약 (뒤 절의 수치에서 그대로 도출되는 것만 적는다) ----
    parts.append("\n## 0. 확인된 사실 요약\n")
    parts.append(
        f"1. **train {idchk['train_rows']:,}행 / test {idchk['test_rows']:,}행**, "
        f"공정 구조 컬럼 총 {len(meta):,}개, station {len(station)}개, line "
        f"{station['line'].nunique()}개.\n"
    )
    parts.append(
        "2. **train 3개 파일(numeric/date/categorical)의 Id가 완전히 같은 순서다** "
        "(`train_file_ids_identical_order` 전부 true). "
        "따라서 Id로 join할 필요 없이 행 위치 기준으로 결합할 수 있다. "
        "100만 행 규모에서 join을 피하는 것은 메모리·시간 양쪽에서 큰 차이를 만든다.\n"
    )
    if "union_is_contiguous" in idchk:
        parts.append(
            f"3. **train Id와 test Id는 겹치지 않고"
            f"(`train_test_id_overlap` = {idchk['train_test_id_overlap']}), "
            f"둘을 합치면 {idchk['union_id_min']}~{idchk['union_id_max']} 구간을 "
            f"빠짐없이 채운다** (`union_is_contiguous` = "
            f"{idchk['union_is_contiguous']}, 누락 Id "
            f"{idchk['missing_ids_in_range']}개). 즉 Id는 전체 부품에 부여된 연속 번호이고 "
            "train/test 는 그 번호 공간을 나눠 가진 것이다.\n"
        )
        parts.append(
            f"4. **test 비율이 Id 전 구간에서 약 50%로 일정하다** "
            f"(3절의 `test_ratio`: "
            f"{idbins['test_ratio'].min():.4f} ~ {idbins['test_ratio'].max():.4f}). "
            "즉 test는 특정 Id 구간을 떼어낸 holdout이 아니라 "
            "**Id 전 구간에 무작위로 섞여 있는 분할**이다.\n"
        )
    parts.append(
        "5. **모든 station이 date 컬럼을 가진다** (4.3절, 시각 컬럼이 없는 station "
        f"{len(no_date)}개). 따라서 date 컬럼의 결측 여부만으로 "
        "'이 부품이 이 설비를 방문했는가'를 52개 station 전부에 대해 판정할 수 있다. "
        "이것이 Step 2에서 공정 경로(path)를 만드는 근거가 된다.\n"
    )
    parts.append(
        f"6. **컬럼이 line 1(station 24, 25)에 심하게 몰려 있다** "
        f"({int(line_summary.loc[line_summary['line'] == 1, 'total'].iloc[0]):,}개 / "
        f"전체 {len(meta):,}개). station 2개가 전체 컬럼의 절반 이상을 차지한다.\n"
    )

    parts.append("\n### 아직 검증되지 않은 것 (다음 Step에서 확인)\n")
    parts.append(
        "- Id가 **시간 순서**로 부여되었는지는 이 Step에서 확인하지 않았다. "
        "만약 그렇다면 위 3·4번과 결합해 심각한 결과가 나온다: "
        "임의의 test 부품 주변 Id에는 정답이 알려진 train 부품이 항상 절반쯤 존재하게 되고, "
        "'이웃 Id의 Response'가 강력한 예측 변수로 작동한다. "
        "이는 공정 물리가 아니라 데이터 분할 방식이 만든 신호이므로 leakage다. "
        "→ Step 3(시간 분석)에서 `Id` vs `부품별 최소 timestamp` 관계로 검증한다.\n"
    )
    parts.append(
        "- 결측이 실제로 '설비 미방문'을 의미하는지는 Step 2에서 검증한다. "
        "현재는 date 컬럼이 모든 station에 존재한다는 구조적 사실까지만 확인했다.\n"
    )

    parts.append("\n## 1. 파일 규모와 parquet 변환 결과\n")
    parts.append(df_to_md(conv))
    parts.append(
        "\n`compression_ratio` = CSV 크기 / parquet 크기. "
        "결측이 매우 많고 값의 종류가 적어 압축률이 높게 나온다. "
        "이 덕분에 컬럼 단위 부분 로딩이 현실적인 비용으로 가능해진다.\n"
    )

    parts.append("\n## 2. Id 정합성\n")
    parts.append("```json\n" + json.dumps(idchk, indent=2, ensure_ascii=False) + "\n```\n")

    parts.append("\n## 3. Id 구간별 train / test 분포\n")
    parts.append(df_to_md(idbins))

    parts.append("\n## 4. 컬럼 구조 (Line / Station)\n")
    parts.append(
        f"- `L{{line}}_S{{station}}_F/D{{n}}` 규칙으로 파싱된 공정 구조 컬럼: "
        f"{len(meta):,}개\n"
    )
    unparsed_desc = ", ".join(
        f"`{name}` ({cnt}개 파일)"
        for name, cnt in unparsed["name"].value_counts().items()
    )
    parts.append(
        f"- 구조 컬럼이 아닌 컬럼: {unparsed_desc}. "
        "즉 Id/Response 를 제외한 모든 컬럼이 공정 구조를 따른다 (파싱 실패 없음).\n"
    )
    parts.append(f"- Line 수: {station['line'].nunique()}개\n")
    parts.append(f"- (line, station) 조합 수: {len(station)}개\n")
    parts.append(f"- 서로 다른 station 번호: {station['station'].nunique()}개\n")

    parts.append("\n### 4.1 Line 단위 요약\n")
    parts.append(df_to_md(line_summary))

    parts.append("\n### 4.2 Station 단위 요약\n")
    parts.append(
        "`col_index_min/max` 는 컬럼명 뒤 전역 일련번호의 범위다. "
        "이 번호가 (line, station) 순서와 함께 단조 증가하면 컬럼명 순서가 "
        "공정 순서를 반영한다고 볼 수 있다.\n"
    )
    parts.append(df_to_md(station))

    parts.append("\n### 4.3 컬럼 종류가 빠진 station\n")
    parts.append(
        f"| 조건 | station 수 | station 번호 |\n|---|---|---|\n"
        f"| 시각(date) 컬럼이 없음 | {len(no_date)} | {no_date['station'].tolist()} |\n"
        f"| 수치(numeric) 컬럼이 없음 | {len(no_numeric)} | {no_numeric['station'].tolist()} |\n"
        f"| 범주(categorical) 컬럼이 없음 | {len(no_categorical)} | "
        f"{no_categorical['station'].tolist()} |\n"
        f"| 시각만 있고 측정값이 전혀 없음 | {len(only_date)} | "
        f"{only_date['station'].tolist()} |\n"
    )
    parts.append(
        "\n해석:\n\n"
        f"- 시각 컬럼이 없는 station이 {len(no_date)}개라는 것은 "
        "**52개 station 전부에 방문 시각이 기록된다**는 뜻이다. "
        "덕분에 '방문 여부'와 '방문 시각'을 어떤 station에 대해서도 동일한 방식으로 뽑을 수 있다.\n"
        f"- 반면 수치 컬럼이 없는 station이 {len(no_numeric)}개 있다 "
        f"({no_numeric['station'].tolist()}). 이 설비들은 측정값 대신 "
        "범주값과 시각만 남긴다. 수치 피처만 쓰는 접근은 이 구간을 통째로 놓친다.\n"
    )
    parts.append("\n### 4.4 컬럼 종류별 총계\n")
    kind_total = (
        meta.groupby("source")["name"].count().rename("columns").reset_index()
    )
    kind_total["share_%"] = 100 * kind_total["columns"] / len(meta)
    parts.append(df_to_md(kind_total))

    parts.append("\n## 5. 컬럼명 일련번호의 단조성 검증\n")
    ordered = station.sort_values(["line", "station"])
    mono = bool(np.all(np.diff(ordered["col_index_min"].to_numpy()) > 0))
    parts.append(
        f"- (line, station) 오름차순으로 정렬했을 때 `col_index_min` 단조 증가: **{mono}**\n"
    )
    parts.append(
        "  - True 이면 컬럼명 일련번호를 공정 순서의 proxy 로 쓸 수 있다는 근거가 된다.\n"
    )

    return "\n".join(parts)


def main() -> None:
    ensure_dirs()
    convert_summary = json.loads(
        (INTERIM_DIR / "convert_summary.json").read_text(encoding="utf-8")
    )

    meta = build_column_metadata()
    station = build_station_summary(meta)
    ids = load_ids()
    sub_ids = load_submission_ids()
    idchk = check_id_consistency(ids, sub_ids)
    idbins = id_bin_distribution(ids["train_numeric"], ids["test_date"])

    meta.to_csv(INTERIM_DIR / "column_metadata.csv", index=False)
    station.to_csv(INTERIM_DIR / "station_summary.csv", index=False)

    report = build_report(convert_summary, meta, station, idchk, idbins)
    out = REPORTS_DIR / "step1_data_structure.md"
    out.write_text(report, encoding="utf-8")

    print(json.dumps(idchk, indent=2, ensure_ascii=False))
    print(f"\ncolumns parsed : {len(meta):,}")
    print(f"stations       : {len(station)}")
    print(f"report         : {out}")


if __name__ == "__main__":
    main()
