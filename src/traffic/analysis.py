"""
Traffic data analysis script.

This script compares key traffic attributes across three years,
computes percentage changes, and outputs a summary CSV.
"""
import argparse
import pandas as pd
import csv
import os

def run_analysis():
    """
    Analyze traffic data across three years.

    Loads cleaned data for three years, computes attribute changes,
    and writes the results to a CSV file.
    """
    parser = argparse.ArgumentParser()
    parser.add_argument('--inputs', nargs=3, required=True)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()

    years = [2018, 2021, 2024]
    dfs = [pd.read_csv(f) for f in args.inputs]
    attrs = ['q_kfz_det_hr', 'q_pkw_det_hr', 'q_lkw_det_hr',
             'v_kfz_det_hr', 'v_pkw_det_hr', 'v_lkw_det_hr']
    results = []
    for i, attr in enumerate(attrs):
        vals = [df[attr].sum() for df in dfs]
        changes = [
            (vals[1] - vals[0]) / vals[0] * 100 if vals[0] else 0,
            (vals[2] - vals[1]) / vals[1] * 100 if vals[1] else 0
        ]
        results.append([attr, f"{changes[0]:.2f}", f"{changes[1]:.2f}"])
    os.makedirs(os.path.dirname(args.output), exist_ok=True)
    with open(args.output, "w", newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["Attribute", "2018_vs_2021", "2021_vs_2024"])
        writer.writerows(results)

if __name__ == "__main__":
    run_analysis()
