import sys
from pathlib import Path

import pandas as pd

# project root is one level up from src/
ROOT = Path(__file__).resolve().parent.parent
INPUT_FILE = ROOT / "data" / "dataset.csv"
OUTPUT_FILE = ROOT / "data" / "processed_dataset.csv"


def remove_duplicates(df):
    # keep the first copy of each row and reset the index
    return df.drop_duplicates(keep="first").reset_index(drop=True)


def process_file(input_path, output_path):
    df = pd.read_csv(input_path)
    clean_df = remove_duplicates(df)

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    clean_df.to_csv(output_path, index=False)

    return {
        "rows_before": len(df),
        "rows_after": len(clean_df),
        "duplicates_removed": len(df) - len(clean_df),
    }


if __name__ == "__main__":
    # use default files unless other paths are given
    input_path = sys.argv[1] if len(sys.argv) > 1 else INPUT_FILE
    output_path = sys.argv[2] if len(sys.argv) > 2 else OUTPUT_FILE

    result = process_file(input_path, output_path)
    print("Rows before       :", result["rows_before"])
    print("Rows after        :", result["rows_after"])
    print("Duplicates removed:", result["duplicates_removed"])
