"""Map incident metadata into broad categories and summarize label coverage."""

import argparse
from pathlib import Path

import pandas as pd


FAULT_LABELS = {
    "mem": "Application Resource Saturation",
    "cpu": "Application Resource Saturation",
    "disk": "Application Resource Saturation",
    "loss": "Downstream Service Issue",
    "socket": "Downstream Service Issue",
    "delay": "Downstream Service Issue",
}


def label_incidents(cases: pd.DataFrame) -> pd.DataFrame:
    labels = cases["fault"].map(FAULT_LABELS).fillna("Unmapped")
    return cases.assign(project_label=labels)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, help="Local Parquet file with a fault column")
    args = parser.parse_args()
    try:
        cases = (
            pd.read_parquet(args.input, columns=["fault"])
            if args.input else pd.DataFrame({"fault": ["cpu", "mem", "disk", "loss", "delay", "unknown"]})
        )
        labels = label_incidents(cases)
    except (OSError, KeyError, ValueError) as error:
        parser.exit(1, f"Could not label cases: {error}\n")

    print(f"Cases: {len(labels)}")
    print(labels["project_label"].value_counts().to_string())


if __name__ == "__main__":
    main()
