#!/usr/bin/env python3

import argparse
import os
import json
import pandas as pd
from pathlib import Path


def generate_df(paths: list[Path]) -> pd.DataFrame:
    rows = []
    for p in paths:
        parts = p.parts

        dataset = parts[parts.index("datasets") + 1]
        velocity = parts[parts.index("velocity") + 1]
        metric = parts[parts.index("metrics") + 1]

        with open(p) as f:
            metric_data = json.load(f)

        rows.append(
            {
                "dataset": dataset,
                "method": velocity,
                "metric": metric,
                "value": metric_data["overall"],
            }
        )

    return pd.DataFrame(rows)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output_dir",
        type=Path,
        help="output directory to store metric file.",
        default=os.getcwd(),
    )
    parser.add_argument(
        "--metric.json",
        dest="metric_paths",
        type=Path,
        nargs="+",
        help="metrics paths",
        required=True,
    )
    args, _ = parser.parse_known_args()

    metrics_df = generate_df(args.metric_paths)
    metrics_df.to_csv(args.output_dir / "report.tsv", sep="\t", index=False)


if __name__ == "__main__":
    main()
