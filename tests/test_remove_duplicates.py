import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT / "src"))

from remove_duplicates import remove_duplicates, process_file

DATA_FILE = ROOT / "data" / "dataset.csv"


def test_duplicates_are_removed():
    df = pd.DataFrame({"a": [1, 1, 2, 3, 3], "b": ["x", "x", "y", "z", "z"]})
    result = remove_duplicates(df)
    assert len(result) == 3
    assert result.duplicated().sum() == 0


def test_first_row_is_kept():
    df = pd.DataFrame({"a": [3, 1, 3, 2, 1]})
    result = remove_duplicates(df)
    assert result["a"].tolist() == [3, 1, 2]


def test_similar_rows_are_not_removed():
    # same value in one column only, so both rows should stay
    df = pd.DataFrame({"a": [1, 1], "b": [10, 11]})
    assert len(remove_duplicates(df)) == 2


def test_no_duplicates():
    df = pd.DataFrame({"a": [1, 2, 3]})
    assert remove_duplicates(df).equals(df)


def test_real_dataset(tmp_path):
    out_file = tmp_path / "processed_dataset.csv"
    result = process_file(DATA_FILE, out_file)

    raw = pd.read_csv(DATA_FILE)
    clean = pd.read_csv(out_file)

    assert clean.duplicated().sum() == 0
    assert list(clean.columns) == list(raw.columns)
    assert result["rows_before"] == 1190
    assert result["rows_after"] == 918
    assert result["duplicates_removed"] == 272
