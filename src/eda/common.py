"""EDA 공통 유틸: 경로, 컬럼명 파싱, 파일별 스키마 정의.

Bosch 데이터의 컬럼명은 `L{line}_S{station}_F{n}` (측정값) / `L{line}_S{station}_D{n}` (시각)
형태로, 컬럼명 자체가 공정 구조(Line -> Station -> Feature)를 담고 있다.
이 모듈은 그 구조를 파싱해 4,000여 개 컬럼을 station 단위로 접어서 볼 수 있게 한다.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

import pyarrow as pa

ROOT = Path(__file__).resolve().parents[2]
RAW_DIR = ROOT / "DATA" / "raw"
PARQUET_DIR = ROOT / "DATA" / "parquet"
INTERIM_DIR = ROOT / "DATA" / "interim"
REPORTS_DIR = ROOT / "reports"

ID_COL = "Id"
TARGET_COL = "Response"

# `L0_S0_F0`, `L3_S51_D4263` 형태를 파싱한다.
_COL_RE = re.compile(r"^L(\d+)_S(\d+)_([FD])(\d+)$")


@dataclass(frozen=True)
class ParsedColumn:
    name: str
    line: int
    station: int
    kind: str  # "F" = 측정값(numeric/categorical), "D" = 시각(date)
    index: int  # 컬럼명 뒤쪽 전역 일련번호 (공정 순서를 반영하는 것으로 보이는 값)


def parse_column(name: str) -> ParsedColumn | None:
    """공정 구조 컬럼이면 ParsedColumn, Id/Response 등 특수 컬럼이면 None."""
    m = _COL_RE.match(name)
    if m is None:
        return None
    return ParsedColumn(
        name=name,
        line=int(m.group(1)),
        station=int(m.group(2)),
        kind=m.group(3),
        index=int(m.group(4)),
    )


def read_header(csv_path: Path) -> list[str]:
    """CSV의 첫 줄만 읽어 컬럼명 리스트를 반환한다 (전체 파일을 읽지 않는다)."""
    with csv_path.open("r", encoding="utf-8") as f:
        header = f.readline().rstrip("\n").rstrip("\r")
    return header.split(",")


# ---------------------------------------------------------------------------
# 파일별 변환 설정
#
# dtype 선택 근거:
#   - Id       : Bosch의 최대 Id는 수백만 규모이므로 int32로 충분하다.
#   - Response : 0/1 이진 레이블이므로 int8.
#   - F(측정값): 소수 3자리 수준의 값이므로 float32로 충분하고 메모리를 절반으로 줄인다.
#   - D(시각)  : 0.01 단위 tick 값이다. float32는 유효숫자 7자리라 1000 이상 구간에서
#                반올림 오차가 생겨 tick 단위 비교가 깨질 수 있으므로 float64를 쓴다.
#   - 범주형   : 문자열. 빈 값은 null로 변환한다.
#
# row_group_rows 선택 근거:
#   RAM 여유가 크지 않으므로 row group 하나가 수백 MB를 넘지 않도록 컬럼 수에 반비례하게
#   잡았다. 너무 작게 잡으면 parquet footer의 column chunk 메타데이터가 폭증하므로
#   (컬럼수 x row group 수) 가 과도해지지 않는 선에서 타협한 값이다.
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class FileSpec:
    stem: str  # 예: "train_numeric"
    feature_type: str  # "numeric" | "date" | "categorical"
    row_group_rows: int

    @property
    def csv_path(self) -> Path:
        return RAW_DIR / f"{self.stem}.csv"

    @property
    def parquet_path(self) -> Path:
        return PARQUET_DIR / f"{self.stem}.parquet"


# Step 1~5(EDA + 문제 정의 검증)에 필요한 파일만 변환한다.
# test_numeric / test_categorical 은 GO/NO-GO 판정 기준에 쓰이지 않으므로 제외했다.
# 필요해지면 이 리스트에 추가하고 스크립트를 다시 돌리면 된다.
FILE_SPECS: list[FileSpec] = [
    FileSpec("train_numeric", "numeric", row_group_rows=50_000),
    FileSpec("train_date", "date", row_group_rows=40_000),
    FileSpec("train_categorical", "categorical", row_group_rows=20_000),
    FileSpec("test_date", "date", row_group_rows=40_000),
]


def build_column_types(columns: list[str], feature_type: str) -> dict[str, pa.DataType]:
    """헤더로부터 pyarrow 컬럼 타입을 명시적으로 만든다.

    타입 추론에 맡기면 블록마다 다른 타입으로 추론되어 변환 오류가 나거나
    (예: 앞부분은 전부 정수라 int64로 추론했는데 뒤에서 소수가 등장) 재현성이 깨진다.
    그래서 전부 명시한다.
    """
    if feature_type == "numeric":
        value_type: pa.DataType = pa.float32()
    elif feature_type == "date":
        value_type = pa.float64()
    elif feature_type == "categorical":
        value_type = pa.string()
    else:
        raise ValueError(f"unknown feature_type: {feature_type}")

    types: dict[str, pa.DataType] = {}
    for col in columns:
        if col == ID_COL:
            types[col] = pa.int32()
        elif col == TARGET_COL:
            types[col] = pa.int8()
        else:
            types[col] = value_type
    return types


def ensure_dirs() -> None:
    for d in (PARQUET_DIR, INTERIM_DIR, REPORTS_DIR):
        d.mkdir(parents=True, exist_ok=True)
