"""Step 2: 결측치 분석 (Issue #2 - task: 결측치 분석)

핵심 질문
    이 데이터의 결측은 "센서 고장/기록 누락"인가, 아니면
    "그 부품이 그 설비를 지나가지 않았다"인가?

    이 구분이 중요한 이유:
      - 센서 고장이라면 결측은 채워야 할 결함이고, 대체(imputation)가 정당하다.
      - 미방문이라면 결측 자체가 정보다. 평균으로 대체하면
        "지나가지 않은 설비를 평균적으로 지나갔다"로 왜곡시켜 정보를 파괴한다.

용어: '방문(visit)'
    이 스크립트에서 '방문'은 부품이 그 설비를 물리적으로 거쳐 갔다는 뜻이다.
    품질 검사에 합격했다는 뜻이 아니다. station의 date 컬럼은 '몇 시에 여기를
    지나갔다'는 시각 기록일 뿐이고, 데이터에 station별 합격/불합격 기록은 없다.
    품질 판정은 부품당 하나인 Response(라인 최종 양품/불량)에만 존재한다.

검증 방법 (station 단위 all-or-nothing 검사)
    한 station에 속한 date 컬럼들을 함께 본다.
      - 센서 고장이면 컬럼마다 따로 비어야 한다      -> partial(일부만 존재)이 많이 관측됨
      - 설비 미방문이면 station 단위로 통째로 비어야 한다 -> partial 이 0에 가까움
    Step 1에서 52개 station 전부에 date 컬럼이 있음을 확인했으므로,
    date 만으로 모든 station의 방문 여부를 동일한 방식으로 판정할 수 있다.

수행 내용
    A. 컬럼별 결측률 (변환 시 수집해 둔 null count 사용 -> 추가 스캔 없음)
    B. station x source 결측률
    C. all-or-nothing 가설 검증 (date 기준)
    D. 부품별 방문 station 수 분포
    E. 공정 경로(path) 그룹 도출
    F. date 와 numeric 의 방문 판정 일치 여부 (교차 검증)

산출물
    DATA/interim/column_null_rates.csv
    DATA/interim/station_missing_summary.csv
    DATA/interim/station_visit_train.npy      # (n_rows, 52) uint8, date 기준 방문 여부
    DATA/interim/path_id_train.npy            # (n_rows,) int32, 경로 그룹 id
    DATA/interim/path_groups.csv
    DATA/interim/station_substructure.csv
    DATA/interim/substructure_id_train.npy    # (n_rows, 4) int16, 코스 번호(-1=미방문)
    DATA/interim/station_substructure_courses.csv
    DATA/interim/substructure_stations.json   # 위 npy 의 열 순서
    reports/step2_missing.md

사용법 (프로젝트 루트에서)
    uv run python src/eda/step2_missing.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.parquet as pq

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from eda.common import (
    ID_COL,
    INTERIM_DIR,
    PARQUET_DIR,
    REPORTS_DIR,
    TARGET_COL,
    ensure_dirs,
)
from eda.step1_structure import SOURCE_LABEL, df_to_md

# 배치 크기: station별 유효값 개수를 담는 int16 중간 배열이
# batch_size x 컬럼수 x 2바이트 이므로, 컬럼이 많은 파일은 배치를 작게 잡는다.
BATCH_ROWS = {
    "train_numeric": 50_000,
    "train_date": 40_000,
    "train_categorical": 20_000,
}


# ---------------------------------------------------------------------------
# A. 컬럼별 결측률 (스캔 없이 계산)
# ---------------------------------------------------------------------------
def column_null_rates(n_rows_by_stem: dict[str, int]) -> pd.DataFrame:
    frames = []
    for stem, label in SOURCE_LABEL.items():
        columns = json.loads(
            (INTERIM_DIR / f"{stem}_columns.json").read_text(encoding="utf-8")
        )
        nulls = np.load(INTERIM_DIR / f"{stem}_null_counts.npy")
        n_rows = n_rows_by_stem[stem]
        df = pd.DataFrame({"source": label, "name": columns, "null_count": nulls})
        df["null_rate"] = df["null_count"] / n_rows
        frames.append(df)
    out = pd.concat(frames, ignore_index=True)
    # Id / Response 는 공정 컬럼이 아니므로 분리해서 본다.
    out["is_feature"] = ~out["name"].isin({ID_COL, TARGET_COL})
    return out


# ---------------------------------------------------------------------------
# station 단위 유효값 개수 행렬 만들기 (스트리밍)
# ---------------------------------------------------------------------------
def build_station_spans(
    col_names: list[str], name_to_station: dict[str, int]
) -> tuple[list[int], dict[int, tuple[int, int]], list[str]]:
    """읽을 컬럼 순서에서 station 별 연속 구간을 찾는다.

    Step 1에서 컬럼명 일련번호가 (line, station) 순으로 단조 증가함을 확인했으므로
    같은 station의 컬럼들은 파일 안에서 연속되어 있을 것으로 기대된다.
    기대가 깨지는 경우를 조용히 넘기지 않기 위해 명시적으로 검사하고 돌려준다.
    """
    stations_in_order: list[int] = []
    spans: dict[int, tuple[int, int]] = {}
    violations: list[str] = []
    for i, name in enumerate(col_names):
        st = name_to_station[name]
        if st in spans:
            start, end = spans[st]
            if i != end:
                violations.append(f"station {st}: column {name} at {i}, expected {end}")
            spans[st] = (start, i + 1)
        else:
            spans[st] = (i, i + 1)
            stations_in_order.append(st)
    return stations_in_order, spans, violations


def station_nonnull_counts(
    stem: str, name_to_station: dict[str, int], n_rows: int
) -> tuple[np.ndarray, list[int], np.ndarray, list[str]]:
    """(n_rows, n_stations) int16 배열: 행마다 station별 '값이 존재하는 컬럼 수'.

    parquet을 배치 단위로 읽어 전체를 메모리에 올리지 않는다.
    """
    path = PARQUET_DIR / f"{stem}.parquet"
    pf = pq.ParquetFile(path)
    all_names = list(pf.schema_arrow.names)
    data_names = [n for n in all_names if n not in {ID_COL, TARGET_COL}]

    stations, spans, violations = build_station_spans(data_names, name_to_station)
    n_cols_per_station = np.array(
        [spans[st][1] - spans[st][0] for st in stations], dtype=np.int16
    )

    counts = np.empty((n_rows, len(stations)), dtype=np.int16)
    offset = 0
    for batch in pf.iter_batches(batch_size=BATCH_ROWS[stem], columns=data_names):
        assert list(batch.schema.names) == data_names, "column order changed"
        nb = batch.num_rows
        valid = np.empty((nb, len(data_names)), dtype=np.int16)
        for j, col in enumerate(batch.columns):
            valid[:, j] = col.is_valid().to_numpy(zero_copy_only=False)
        for k, st in enumerate(stations):
            s, e = spans[st]
            counts[offset : offset + nb, k] = valid[:, s:e].sum(axis=1)
        offset += nb
    pf.close()
    assert offset == n_rows, f"{stem}: read {offset} rows, expected {n_rows}"
    return counts, stations, n_cols_per_station, violations


# ---------------------------------------------------------------------------
# C. all-or-nothing 가설 검증
# ---------------------------------------------------------------------------
def all_or_nothing_summary(
    counts: np.ndarray, stations: list[int], n_cols: np.ndarray, n_rows: int
) -> pd.DataFrame:
    none = (counts == 0).sum(axis=0)
    full = (counts == n_cols[None, :]).sum(axis=0)
    partial = n_rows - none - full
    return pd.DataFrame(
        {
            "station": stations,
            "n_date_cols": n_cols,
            "rows_none": none,
            "rows_full": full,
            "rows_partial": partial,
            "visit_rate": (n_rows - none) / n_rows,
            "partial_rate": partial / n_rows,
        }
    )


# 숫자를 한국어로 읽었을 때 받침 유무. station 번호 뒤 조사를 고르는 데 쓴다.
# 0 영 / 1 일 / 3 삼 / 6 육 / 7 칠 / 8 팔 -> 받침 있음, 2 이 / 4 사 / 5 오 / 9 구 -> 없음
_HAS_FINAL_CONSONANT = {0: True, 1: True, 2: False, 3: True, 4: False,
                        5: False, 6: True, 7: True, 8: True, 9: False}


def josa(n: int, with_final: str, without_final: str) -> str:
    """숫자 n 뒤에 붙일 조사를 고른다 (예: josa(24, "은", "는") -> "는")."""
    return with_final if _HAS_FINAL_CONSONANT[n % 10] else without_final


# ---------------------------------------------------------------------------
# G. partial 이 몰린 station의 내부 구조
# ---------------------------------------------------------------------------
# partial 비율이 이 값을 넘는 station은 'station = 방문 판정 단위' 가정이 깨진 것으로 보고
# 내부 구조를 따로 조사한다. 나머지 station의 partial 은 1e-4 수준이라
# 이 경계는 실제 분포에서 충분히 떨어져 있다.
PARTIAL_THRESHOLD = 1e-3


def within_station_patterns(
    stations_to_check: list[int], name_to_station: dict[str, int], n_rows: int
) -> tuple[pd.DataFrame, dict[int, pd.DataFrame], np.ndarray, pd.DataFrame]:
    """station 내부에서 date 컬럼들이 어떤 조합으로 함께 존재하는지 조사한다.

    구분하려는 두 가설:
      - 무작위 센서 누락  : 유효 컬럼 수가 넓게 퍼지고, 고유 패턴이 방문 부품 수에
                            가깝게 많아진다 (거의 모든 부품이 서로 다른 패턴).
      - station 내부 분기 : 유효 컬럼 수가 몇 개 값에 뭉치고, 고유 패턴 수가
                            방문 부품 수에 비해 훨씬 적다.

    집계와 함께 부품별 '코스 번호'도 돌려준다. 같은 date 컬럼 조합을 가진 부품에
    같은 번호를 붙인 것으로, 빈도 내림차순(0 = 가장 흔한 코스)이며 미방문은 -1이다.
    Step 3에서 코스별 불량률을 재는 데 쓴다.
    """
    pf = pq.ParquetFile(PARQUET_DIR / "train_date.parquet")
    all_names = [n for n in pf.schema_arrow.names if n not in {ID_COL, TARGET_COL}]
    target = set(stations_to_check)
    sel = [n for n in all_names if name_to_station[n] in target]
    stations, spans, _ = build_station_spans(sel, name_to_station)

    nonnull = {st: np.empty(n_rows, dtype=np.int16) for st in stations}
    packed = {
        st: np.empty((n_rows, ((spans[st][1] - spans[st][0]) + 7) // 8), dtype=np.uint8)
        for st in stations
    }

    offset = 0
    for batch in pf.iter_batches(batch_size=40_000, columns=sel):
        nb = batch.num_rows
        valid = np.empty((nb, len(sel)), dtype=np.uint8)
        for j, col in enumerate(batch.columns):
            valid[:, j] = col.is_valid().to_numpy(zero_copy_only=False)
        for st in stations:
            s, e = spans[st]
            block = valid[:, s:e]
            nonnull[st][offset : offset + nb] = block.sum(axis=1, dtype=np.int16)
            packed[st][offset : offset + nb] = np.packbits(block, axis=1)
        offset += nb
    pf.close()
    assert offset == n_rows

    summary_rows = []
    details: dict[int, pd.DataFrame] = {}
    course_rows = []
    # 부품 x station 코스 번호. 열 순서는 stations 와 같다.
    course_ids = np.full((n_rows, len(stations)), -1, dtype=np.int16)
    for k, st in enumerate(stations):
        ncols = spans[st][1] - spans[st][0]
        vis = nonnull[st] > 0
        nv = int(vis.sum())
        nonnull_vis = nonnull[st][vis]
        vc = pd.Series(nonnull_vis).value_counts().sort_values(ascending=False)

        pv = np.ascontiguousarray(packed[st][vis])
        view = pv.view(np.dtype((np.void, pv.shape[1]))).ravel()
        first, inv, pcnt = np.unique(
            view, return_index=True, return_inverse=True, return_counts=True
        )[1:]
        # 코스 번호는 빈도 내림차순으로 붙인다 (0 = 가장 흔한 코스).
        order = np.argsort(pcnt)[::-1]
        rank = np.empty(len(order), dtype=np.int16)
        rank[order] = np.arange(len(order), dtype=np.int16)
        course_ids[vis, k] = rank[inv.ravel()]
        pcnt_sorted = pcnt[order]
        course_rows.append(
            pd.DataFrame(
                {
                    "station": st,
                    "course_id": np.arange(len(order), dtype=np.int32),
                    "n_parts": pcnt_sorted,
                    "share_of_visitors_%": 100 * pcnt_sorted / nv,
                    # 같은 코스면 유효 컬럼 조합이 같으므로 대표 1건에서 읽으면 된다.
                    "nonnull_date_cols": nonnull_vis[first[order]],
                }
            )
        )

        summary_rows.append(
            {
                "station": st,
                "n_date_cols": ncols,
                "visitors": nv,
                "distinct_nonnull_counts": int(vc.size),
                "most_common_nonnull_count": int(vc.index[0]),
                "its_share_%": 100 * vc.iloc[0] / nv,
                "distinct_patterns": int(pcnt.size),
                "patterns_per_1k_visitors": 1000 * pcnt.size / nv,
                "top1_pattern_share_%": 100 * pcnt_sorted[0] / nv,
                "top5_pattern_share_%": 100 * pcnt_sorted[:5].sum() / nv,
            }
        )
        d = vc.head(8).reset_index()
        d.columns = ["nonnull_date_cols", "n_parts"]
        d["share_of_visitors_%"] = 100 * d["n_parts"] / nv
        details[st] = d

    courses = pd.concat(course_rows, ignore_index=True)
    return pd.DataFrame(summary_rows), details, course_ids, courses


# ---------------------------------------------------------------------------
# E. 경로 그룹
# ---------------------------------------------------------------------------
def path_groups(visited: np.ndarray) -> tuple[np.ndarray, pd.DataFrame]:
    """방문 패턴(52비트)이 같은 부품을 하나의 경로 그룹으로 묶는다.

    52개 bool을 7바이트로 packbits 한 뒤 void 타입으로 보고 np.unique 를 쓴다.
    (n x 52) 배열에 axis=0 unique 를 직접 걸면 52개 키 lexsort 가 되어 훨씬 느리다.
    """
    packed = np.ascontiguousarray(np.packbits(visited.astype(np.uint8), axis=1))
    view = packed.view(np.dtype((np.void, packed.shape[1]))).ravel()
    uniq, path_id, counts = np.unique(view, return_inverse=True, return_counts=True)

    n_station = visited.shape[1]
    patterns = np.unpackbits(
        np.frombuffer(uniq.tobytes(), dtype=np.uint8).reshape(len(uniq), -1), axis=1
    )[:, :n_station]

    order = np.argsort(-counts)
    df = pd.DataFrame(
        {
            "path_id": order,
            "n_parts": counts[order],
            "n_stations_visited": patterns[order].sum(axis=1),
        }
    )
    df["share_%"] = 100 * df["n_parts"] / len(visited)
    df["cum_share_%"] = df["share_%"].cumsum()
    df["pattern"] = ["".join(map(str, patterns[i])) for i in order]
    return path_id.astype(np.int32), df


# ---------------------------------------------------------------------------
# 리포트
# ---------------------------------------------------------------------------
def build_report(
    n_rows: int,
    nullrates: pd.DataFrame,
    station_summary: pd.DataFrame,
    aon: pd.DataFrame,
    visits_hist: pd.DataFrame,
    paths: pd.DataFrame,
    consistency: pd.DataFrame,
    violations: dict[str, list[str]],
    empty_rows: dict[str, int],
    substructure: pd.DataFrame,
    substructure_detail: dict[int, pd.DataFrame],
    courses: pd.DataFrame,
) -> str:
    feat = nullrates[nullrates["is_feature"]]
    p: list[str] = []
    p.append("# Step 2. 결측치 분석\n")
    p.append(
        "Issue #2 / task: `결측치 분석`\n\n"
        "`src/eda/step2_missing.py` 실행 결과만을 근거로 작성했다. "
        "표는 모두 train 기준(1,183,747행)이다.\n\n"
        "이 문서에 그림을 넣지 않은 것은 의도적이다. 여기서 다루는 것은 "
        "52개 station의 개별 수치이고, 표가 그림보다 정확하며 git diff 로 "
        "변경을 검토할 수 있다. 추세를 봐야 하는 Step 4(시간 분석)에서 그림을 도입한다.\n"
    )

    # ---- 0. 결론 ----
    partial_total = int(aon["rows_partial"].sum())
    dirty = aon[aon["partial_rate"] > PARTIAL_THRESHOLD]
    clean = aon[aon["partial_rate"] <= PARTIAL_THRESHOLD]
    dirty_partial = int(dirty["rows_partial"].sum())
    no_full = aon[(aon["rows_full"] == 0) & (aon["rows_partial"] > 0)]

    p.append("\n## 0. 결론\n")
    p.append(
        "**결측은 센서 누락이 아니라 '해당 공정을 지나가지 않았다'를 의미한다.** "
        "단, 그 '공정'의 단위가 항상 station인 것은 아니다. 두 갈래로 나뉜다.\n"
    )
    p.append(
        "\n### 먼저 용어부터: '방문'과 '방문 판정 단위'\n\n"
        "**'방문(visit)'은 부품이 그 설비를 물리적으로 거쳐 갔다는 뜻이며, "
        "품질 검사에 합격했다는 뜻이 아니다.** date 컬럼은 '몇 시에 여기를 지나갔다'는 "
        "시각 기록일 뿐이고, 데이터에 **station별 합격/불합격 기록은 존재하지 않는다.** "
        "품질 판정은 부품당 하나뿐인 `Response`(라인 전체를 거친 뒤의 최종 양품/불량)에만 "
        "있다. 따라서 결측이 나타낼 수 있는 것은 '여기서 떨어졌다'가 아니라 "
        "'그 시각에 그 설비에 이 부품이 없었다' 하나뿐이다.\n\n"
        "그래서 **'미방문'은 거쳐야 할 공정을 빠뜨렸다는 뜻이 아니라, "
        "'이 부품의 공정 경로에 그 설비가 애초에 없었다'는 뜻이다.** "
        "라인에는 여러 종류의 제품이 흐르고 제품마다 거치는 설비가 다르다(E절 참고).\n\n"
        "**'방문 판정 단위'**는 '이 부품이 여기를 거쳤는가?'라는 질문에 예/아니오로 "
        "답할 수 있는 최소 덩어리를 말한다. 한 station의 date 컬럼이 전부 채워지거나 전부 "
        "비거나 둘 중 하나라면 그 station은 쪼갤 수 없는 덩어리이므로 판정 단위가 되고, "
        "일부만 채워지는 부품이 대다수라면 실제 판정 단위는 station보다 작다는 뜻이다.\n"
    )

    p.append(
        f"\n**(1) {len(clean)}개 station: station 자체가 방문 판정 단위다.**\n\n"
        f"partial(일부 컬럼만 존재) 비율이 최대 {clean['partial_rate'].max():.2e} 로, "
        "부품 하나는 그 station에 대해 '전부 기록됨' 또는 '전혀 기록 안 됨' 둘 중 하나다. "
        f"{len(clean[clean['rows_partial'] == 0])}개 station은 partial이 정확히 0건이다.\n"
    )
    p.append(
        f"\n**(2) {len(dirty)}개 station({dirty['station'].tolist()}): "
        "station이 방문 판정 단위가 아니다.**\n\n"
        f"전체 partial {partial_total:,}건 중 **{dirty_partial:,}건"
        f"({100 * dirty_partial / partial_total:.2f}%)**이 이 station들에서 나온다 "
        f"(나머지 {partial_total - dirty_partial}건이 다른 station에 흩어져 있다). "
        f"특히 station {no_full['station'].tolist()}는 `rows_full` = 0 이다. "
        "즉 **모든 컬럼이 채워진 부품이 단 하나도 없다.** "
        "센서가 무작위로 누락된다면 '전부 채워진 부품'이 어느 정도는 있어야 하므로, "
        "이 0은 누락이 아니라 구조를 가리킨다. G절에서 별도로 검증했다.\n"
    )
    ex_clean = clean.sort_values("rows_full", ascending=False).iloc[0]
    ex_dirty = (
        (no_full if len(no_full) else dirty)
        .sort_values("rows_partial", ascending=False)
        .iloc[0]
    )
    p.append(
        "\n두 유형의 대비를 실제 수치로 보면 (C절 표에서 발췌):\n\n"
        "| station | date 컬럼 수 | 전부 빔 = 미방문 | 전부 채워짐 = 방문 | 일부만 채워짐 |\n"
        "|---|---|---|---|---|\n"
        f"| {int(ex_clean['station'])} (유형 1) | {int(ex_clean['n_date_cols'])} | "
        f"{int(ex_clean['rows_none']):,} | {int(ex_clean['rows_full']):,} | "
        f"{int(ex_clean['rows_partial']):,} |\n"
        f"| {int(ex_dirty['station'])} (유형 2) | {int(ex_dirty['n_date_cols'])} | "
        f"{int(ex_dirty['rows_none']):,} | {int(ex_dirty['rows_full']):,} | "
        f"{int(ex_dirty['rows_partial']):,} |\n\n"
        f"station {int(ex_clean['station'])}{josa(int(ex_clean['station']), '은', '는')} "
        "'일부만'이 0건이라 방문 여부가 깔끔하게 갈린다. "
        f"station {int(ex_dirty['station'])}{josa(int(ex_dirty['station']), '은', '는')} "
        "반대로 '전부 채워짐'이 0건이고, "
        "이 station에 들른 부품이 전부 '일부만'에 들어간다. 즉 이 station의 date 컬럼 "
        "전체를 거치는 경로 자체가 존재하지 않으므로, station 하나를 통째로 놓고 방문 "
        "여부를 묻는 질문이 성립하지 않는다.\n"
    )

    p.append(
        "\n### 이 결론이 이후 작업에 강제하는 것\n\n"
        "1. **결측을 평균/중앙값으로 대체해서는 안 된다.** 대체는 '지나가지 않은 공정을 "
        "지나간 것처럼' 만들어 실제 정보를 파괴한다.\n"
        "2. **결측 패턴 자체가 피처다.** 방문 여부 벡터가 부품의 공정 경로를 나타낸다.\n"
        f"3. **station {dirty['station'].tolist()}는 station 단위로 뭉개면 안 된다.** "
        "이 station들은 내부에 분기가 있으므로, 방문 여부를 station 단위로만 요약하면 "
        "그 안의 경로 차이가 사라진다. Step 1에서 확인했듯 station 24, 25는 전체 컬럼의 "
        "55%를 차지하므로 손실이 크다.\n"
    )
    p.append(
        f"\n경로 그룹은 station 단위 방문 여부 기준으로 **{len(paths):,}개**로 나뉘었다. "
        f"상위 1개 경로가 전체의 {paths['share_%'].iloc[0]:.1f}%, "
        f"상위 10개가 {paths['cum_share_%'].iloc[min(9, len(paths) - 1)]:.1f}%를 덮는다.\n"
    )

    # ---- A ----
    p.append("\n## A. 컬럼별 결측률\n")
    desc = (
        feat.groupby("source")["null_rate"]
        .agg(
            columns="count",
            mean="mean",
            p25=lambda s: s.quantile(0.25),
            median="median",
            p75=lambda s: s.quantile(0.75),
            min="min",
            max="max",
        )
        .reset_index()
    )
    p.append(df_to_md(desc))
    fully_missing = feat[feat["null_rate"] == 1.0]
    fully_present = feat[feat["null_rate"] == 0.0]
    p.append(
        f"\n- 전부 결측인 컬럼(`null_rate` = 1.0): **{len(fully_missing)}개** "
        f"-> 어떤 부품에도 값이 없으므로 정보가 0이다. 모델링 시 제거 대상이다.\n"
        f"- 전부 관측된 컬럼(`null_rate` = 0.0): **{len(fully_present)}개**\n"
    )
    if len(fully_missing):
        p.append(
            "\n전부 결측인 컬럼 목록:\n\n"
            + df_to_md(fully_missing[["source", "name"]].reset_index(drop=True), 30)
            + "\n"
        )

    # ---- B ----
    p.append("\n## B. station x source 결측률\n")
    p.append(
        "`*_null_rate` 는 해당 station의 그 종류 컬럼들 전체의 평균 결측률이다. "
        "`n_*_cols` = 0 인 칸은 그 종류의 컬럼이 존재하지 않는다는 뜻이며, "
        "이때 옆의 `*_null_rate` 0 은 '결측이 없다'가 아니라 '해당 없음'으로 읽어야 한다.\n"
    )
    p.append(df_to_md(station_summary))

    # ---- C ----
    p.append("\n## C. all-or-nothing 가설 검증 (date 기준)\n")
    p.append(
        "각 행(부품)에 대해 station의 date 컬럼 중 몇 개가 값을 갖는지 세고,\n\n"
        "- `rows_none` : 하나도 없음 (미방문으로 해석)\n"
        "- `rows_full` : 전부 있음 (방문으로 해석)\n"
        "- `rows_partial` : 일부만 있음 (**센서 누락 가설이 맞다면 여기가 커야 한다**)\n"
    )
    p.append(df_to_md(aon))
    p.append(
        f"\n`rows_partial` 합계 = **{partial_total:,}** "
        f"(전체 판정 {n_rows * len(aon):,}건 대비 "
        f"{100 * partial_total / (n_rows * len(aon)):.4f}%).\n"
    )
    p.append(
        f"\n그런데 이 partial은 고르게 퍼져 있지 않고 **station "
        f"{dirty['station'].tolist()} 에 {100 * dirty_partial / partial_total:.2f}% "
        "가 집중되어 있다.** 따라서 '전체 1% 미만이니 무시해도 된다'고 넘기면 안 되고, "
        "두 집단을 나눠서 봐야 한다.\n"
    )
    p.append("\n### C-1. partial 이 사실상 없는 station\n")
    p.append(
        f"- station 수: {len(clean)}개 (그중 partial 정확히 0건: "
        f"{len(clean[clean['rows_partial'] == 0])}개)\n"
        f"- partial 비율 최대: {clean['partial_rate'].max():.2e} "
        f"(부품 {int(clean['rows_partial'].max()):,}개 수준)\n"
        "- 해석: 무작위 센서 누락 가설은 기각된다. 이 station들에서는 "
        "**station = 방문 판정 단위**가 성립한다.\n"
    )
    p.append("\n### C-2. partial 이 집중된 station\n")
    p.append(df_to_md(dirty.reset_index(drop=True)))
    p.append(
        "\n- station 24, 25는 `rows_full` = 0 이다. 방문한 부품 전부가 partial이라는 뜻이고, "
        "이는 '이 station의 date 컬럼 전체를 다 지나는 경로가 존재하지 않는다'는 의미다.\n"
        "- station 29, 30은 full 과 partial 이 섞여 있다.\n"
        "- 어느 쪽이든 무작위 누락으로는 설명되지 않는다. G절에서 검증한다.\n"
    )
    if violations:
        p.append(
            "\n**주의**: station 컬럼 연속성 위반이 발견되었다 -> "
            f"{json.dumps(violations, ensure_ascii=False)}\n"
        )
    else:
        p.append(
            "\n(station별 컬럼이 파일 안에서 연속 배치되어 있다는 것도 함께 검증했다. "
            "위반 0건.)\n"
        )

    # ---- D ----
    p.append("\n## D. 부품별 방문 station 수 분포\n")
    p.append(df_to_md(visits_hist))
    top2 = visits_hist.nlargest(2, "n_parts")
    p.append(
        f"\n- 최대 방문 station 수는 {int(visits_hist['n_stations_visited'].max())}개다. "
        "52개 station 전부를 지나는 부품은 없다.\n"
        f"- 분포가 두 값에 몰려 있다: "
        + ", ".join(
            f"{int(n)}개 station({s:.1f}%)"
            for n, s in zip(
                top2["n_stations_visited"], top2["share_%"], strict=True
            )
        )
        + ". 주요 제품 경로가 두 종류라는 뜻으로 보인다(추정, Step 3에서 시간·불량률과 "
        "함께 재확인).\n"
    )
    p.append(
        f"\n- **방문 station이 0개인 부품이 {int(empty_rows['date_empty']):,}개 있다.** "
        f"이 부품들은 date 기록이 전혀 없다. 그중 numeric 도 전부 비어 있는 부품은 "
        f"{int(empty_rows['date_and_numeric_empty']):,}개, categorical 까지 전부 비어 "
        f"있는 부품은 {int(empty_rows['all_three_empty']):,}개다.\n"
        "  -> 어떤 피처도 갖지 않는 행이므로 모델 입력으로 쓸 수 없다. "
        "Step 3에서 이 행들의 Response 를 확인해야 한다. 만약 이 행들에 불량이 몰려 있다면 "
        "'데이터가 없는 것 자체가 불량 신호'인 셈이어서 별도 취급이 필요하다.\n"
    )

    # ---- E ----
    p.append("\n## E. 공정 경로(path) 그룹\n")
    p.append(
        f"- 고유 경로 수: **{len(paths):,}개**\n"
        f"- `pattern` 은 station 순서대로 방문(1)/미방문(0)을 이어붙인 52자리 문자열이다.\n"
    )
    p.append("\n### 상위 20개 경로\n")
    p.append(df_to_md(paths.head(20).reset_index(drop=True)))
    tail = paths[paths["n_parts"] < 100]
    p.append(
        f"\n- 부품 수 100개 미만인 희소 경로: **{len(tail):,}개** "
        f"(경로 수의 {100 * len(tail) / len(paths):.1f}%, "
        f"부품 수로는 {100 * tail['n_parts'].sum() / n_rows:.2f}%)\n"
        "  -> 경로를 그대로 범주형 피처로 쓰면 대부분의 경로에 표본이 거의 없다. "
        "Step 3 이후에는 경로 원본보다 'station 방문 여부 52차원' 쪽이 다루기 쉽다.\n"
    )

    # ---- F ----
    p.append("\n## F. date 와 numeric 의 방문 판정 일치 여부\n")
    p.append(
        "date 가 '방문했다'고 말하는데 numeric 값이 하나도 없는 경우가 있는지 확인한다. "
        "일치하지 않으면 방문 여부의 근거를 date 로 단일화할 수 없다.\n"
    )
    p.append(df_to_md(consistency))
    mism = int(consistency["date_visit_but_no_numeric"].sum())
    p.append(
        f"\n- 불일치 합계: **{mism:,}건**. "
        "수치 컬럼이 아예 없는 station(42, 46)은 구조상 numeric 이 비는 것이 정상이므로 "
        "표에서 `n_numeric_cols` = 0 으로 구분해 두었다.\n"
    )

    # ---- G ----
    p.append("\n## G. partial 이 집중된 station의 내부 구조\n")
    p.append(
        "C절에서 station 단위 가정이 깨진 station들을 대상으로, 그 안에서 date 컬럼들이 "
        "어떤 조합으로 함께 나타나는지 조사했다. 두 가설을 구분하는 것이 목적이다.\n\n"
        "| | 무작위 센서 누락이라면 | station 내부 분기라면 |\n|---|---|---|\n"
        "| 유효 컬럼 수 | 넓게 퍼진다 | 몇 개 값에 뭉친다 |\n"
        "| 고유 패턴 수 | 방문 부품 수에 가깝다 | 훨씬 적다 |\n"
    )
    p.append("\n" + df_to_md(substructure))
    p.append(
        "\n`patterns_per_1k_visitors` 가 핵심 지표다. 무작위 누락이면 부품마다 패턴이 "
        "달라지므로 이 값이 1000에 가까워야 한다.\n"
    )
    for st, d in substructure_detail.items():
        p.append(f"\n### station {st}: 유효 date 컬럼 수 상위 분포\n")
        p.append(df_to_md(d))
    p.append("\n### 판정\n")
    worst = substructure["patterns_per_1k_visitors"].max()
    p.append(
        f"- 방문 부품 1,000개당 고유 패턴 수가 최대 {worst:.1f}개다 "
        "(무작위 누락이면 1000에 가까워야 함).\n"
        f"- 유효 컬럼 수도 소수의 값에 집중된다 (최빈값 점유율 "
        f"{substructure['its_share_%'].min():.1f}% ~ "
        f"{substructure['its_share_%'].max():.1f}%).\n"
        "- **무작위 센서 누락 가설은 기각된다.** 이 station들은 내부에 유한한 개수의 "
        "하위 경로를 가진 구조물이고, station 하나가 실제로는 여러 설비/공정의 묶음이다.\n"
    )

    p.append("\n### G-1. 코스별 규모 (station 내부 하위 경로)\n")
    p.append(
        "같은 date 컬럼 조합을 갖는 부품을 하나의 **코스**로 묶고 빈도 내림차순으로 "
        "번호를 붙였다(0 = 가장 흔한 코스). 부품별 코스 번호는 "
        "`DATA/interim/substructure_id_train.npy` 에 저장했고, Step 3에서 "
        "**코스별 불량률**을 재는 데 쓴다. 그때 표본이 작은 코스는 불량률이 우연히 크게 "
        "흔들리므로, 아래 `n_parts` 로 해석 가능한 코스를 먼저 걸러야 한다.\n"
    )
    p.append("\n" + df_to_md(courses.groupby("station").head(3).reset_index(drop=True)))
    p.append(
        f"\n코스 총 개수는 {len(courses):,}개이며 전체 목록은 "
        "`DATA/interim/station_substructure_courses.csv` 에 있다.\n"
    )

    p.append("\n## 다음 Step 으로 넘기는 것\n")
    p.append(
        "- `DATA/interim/station_visit_train.npy` (n x 52 uint8): station 단위 방문 여부\n"
        "- `DATA/interim/path_id_train.npy` (n,) int32: 경로 그룹 id\n"
        "- `DATA/interim/substructure_id_train.npy` (n x 4) int16: "
        "station 24/25/29/30 의 코스 번호 (-1 = 미방문)\n"
        "- `DATA/interim/column_null_rates.csv`: 컬럼별 결측률 (전부 결측 163개 컬럼 식별용)\n"
        "- Step 3에서 이 산출물과 Response 를 결합해 **경로별/설비별 불량률 차이**를 본다. "
        "판정 기준 3번(신호 존재 여부)이 거기서 검증된다.\n"
    )
    p.append(
        "\n### Step 2에서 확인되어 이후 단계에 넘기는 제약\n\n"
        "1. 결측 대체 금지 (근거: 0절, C절)\n"
        f"2. 전부 결측인 {len(fully_missing)}개 컬럼 제거\n"
        f"3. station {dirty['station'].tolist()}는 station 단위 요약만으로 다루지 말 것 "
        "(근거: G절)\n"
        f"4. 피처가 전혀 없는 {int(empty_rows['all_three_empty']):,}개 행의 처리 방침 결정 필요 "
        "(근거: D절)\n"
    )
    return "\n".join(p)


def main() -> None:
    ensure_dirs()
    summary = {
        d["stem"]: d
        for d in json.loads(
            (INTERIM_DIR / "convert_summary.json").read_text(encoding="utf-8")
        )
    }
    n_rows_by_stem = {stem: summary[stem]["n_rows"] for stem in SOURCE_LABEL}
    n_rows = n_rows_by_stem["train_numeric"]

    meta = pd.read_csv(INTERIM_DIR / "column_metadata.csv")
    name_to_station = dict(zip(meta["name"], meta["station"], strict=True))

    # ---- A ----
    nullrates = column_null_rates(n_rows_by_stem)
    nullrates.to_csv(INTERIM_DIR / "column_null_rates.csv", index=False)

    # ---- station별 유효값 개수 (3개 파일) ----
    counts: dict[str, np.ndarray] = {}
    stations_by_stem: dict[str, list[int]] = {}
    ncols_by_stem: dict[str, np.ndarray] = {}
    violations: dict[str, list[str]] = {}
    for stem in SOURCE_LABEL:
        print(f"[{stem}] scanning station-level validity ...", flush=True)
        c, sts, ncol, viol = station_nonnull_counts(
            stem, name_to_station, n_rows_by_stem[stem]
        )
        counts[stem], stations_by_stem[stem], ncols_by_stem[stem] = c, sts, ncol
        if viol:
            violations[stem] = viol[:10]

    stations = stations_by_stem["train_date"]

    # ---- B ----
    station_summary = pd.DataFrame({"station": stations})
    for stem, label in SOURCE_LABEL.items():
        c, sts, ncol = counts[stem], stations_by_stem[stem], ncols_by_stem[stem]
        # int16 합을 그대로 쓰면 오버플로 위험이 있으므로 누적 dtype을 명시한다.
        rate = 1 - c.sum(axis=0, dtype=np.int64) / (
            ncol.astype(np.int64) * n_rows_by_stem[stem]
        )
        s = pd.DataFrame(
            {"station": sts, f"n_{label}_cols": ncol, f"{label}_null_rate": rate}
        )
        station_summary = station_summary.merge(s, on="station", how="left")
    station_summary = station_summary.fillna(0)
    station_summary.to_csv(INTERIM_DIR / "station_missing_summary.csv", index=False)

    # ---- C ----
    aon = all_or_nothing_summary(
        counts["train_date"], stations, ncols_by_stem["train_date"], n_rows
    )

    # ---- D ----
    visited = (counts["train_date"] > 0).astype(np.uint8)
    np.save(INTERIM_DIR / "station_visit_train.npy", visited)
    per_row = visited.sum(axis=1)
    vh = pd.Series(per_row).value_counts().sort_index().reset_index()
    vh.columns = ["n_stations_visited", "n_parts"]
    vh["share_%"] = 100 * vh["n_parts"] / n_rows

    # ---- E ----
    path_id, paths = path_groups(visited)
    np.save(INTERIM_DIR / "path_id_train.npy", path_id)
    paths.to_csv(INTERIM_DIR / "path_groups.csv", index=False)

    # ---- F ----
    num_visited = counts["train_numeric"] > 0
    num_stations = stations_by_stem["train_numeric"]
    num_idx = {st: i for i, st in enumerate(num_stations)}
    rows = []
    for k, st in enumerate(stations):
        j = num_idx.get(st)
        n_num_cols = int(ncols_by_stem["train_numeric"][j]) if j is not None else 0
        date_vis = visited[:, k] == 1
        # numeric 컬럼이 애초에 없는 station(42, 46)은 numeric 이 비는 것이 정상이므로
        # 불일치로 세지 않는다. n_numeric_cols = 0 으로 구분된다.
        mism = (
            int(date_vis.sum() - (num_visited[:, j] & date_vis).sum())
            if j is not None
            else 0
        )
        rows.append(
            {
                "station": st,
                "n_numeric_cols": n_num_cols,
                "date_visits": int((visited[:, k] == 1).sum()),
                "date_visit_but_no_numeric": mism,
            }
        )
    consistency = pd.DataFrame(rows)

    # ---- D 보조: 어떤 피처도 없는 행 ----
    date_empty = counts["train_date"].sum(axis=1, dtype=np.int64) == 0
    num_empty = counts["train_numeric"].sum(axis=1, dtype=np.int64) == 0
    cat_empty = counts["train_categorical"].sum(axis=1, dtype=np.int64) == 0
    empty_rows = {
        "date_empty": int(date_empty.sum()),
        "date_and_numeric_empty": int((date_empty & num_empty).sum()),
        "all_three_empty": int((date_empty & num_empty & cat_empty).sum()),
    }

    # ---- G: partial 이 집중된 station의 내부 구조 ----
    dirty_stations = aon.loc[
        aon["partial_rate"] > PARTIAL_THRESHOLD, "station"
    ].tolist()
    print(f"[G] substructure check on stations {dirty_stations} ...", flush=True)
    substructure, substructure_detail, course_ids, courses = within_station_patterns(
        dirty_stations, name_to_station, n_rows
    )
    substructure.to_csv(INTERIM_DIR / "station_substructure.csv", index=False)
    # Step 3에서 코스별 불량률을 재려면 부품 단위 코스 번호가 필요하다.
    # 열 순서를 추측하지 않도록 station 목록을 함께 남긴다.
    np.save(INTERIM_DIR / "substructure_id_train.npy", course_ids)
    courses.to_csv(INTERIM_DIR / "station_substructure_courses.csv", index=False)
    (INTERIM_DIR / "substructure_stations.json").write_text(
        json.dumps(substructure["station"].tolist()), encoding="utf-8"
    )

    report = build_report(
        n_rows,
        nullrates,
        station_summary,
        aon,
        vh,
        paths,
        consistency,
        violations,
        empty_rows,
        substructure,
        substructure_detail,
        courses,
    )
    out = REPORTS_DIR / "step2_missing.md"
    out.write_text(report, encoding="utf-8")

    print(f"\npartial total       : {int(aon['rows_partial'].sum()):,}")
    print(f"  of which stations {dirty_stations}: "
          f"{int(aon.loc[aon['partial_rate'] > PARTIAL_THRESHOLD, 'rows_partial'].sum()):,}")
    print(f"unique paths        : {len(paths):,}")
    print(f"visits per part     : min={per_row.min()} max={per_row.max()}")
    print(f"fully missing cols  : {int((nullrates['null_rate'] == 1.0).sum())}")
    print(f"empty rows          : {empty_rows}")
    print("substructure        :")
    print(
        substructure[
            ["station", "n_date_cols", "visitors", "distinct_patterns",
             "patterns_per_1k_visitors", "most_common_nonnull_count", "its_share_%"]
        ].to_string(index=False)
    )
    print(f"report              : {out}")


if __name__ == "__main__":
    main()
