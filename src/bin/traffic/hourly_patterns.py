import argparse
import pandas as pd
import os
import sys
sys.path.append('../src/bin/traffic')
from traffic import prepare_hourly_data, plot_hourly_patterns

def run():
    parser = argparse.ArgumentParser()
    parser.add_argument('--inputs', nargs=3, required=True)
    parser.add_argument('--years', nargs=3, type=int, required=True)
    parser.add_argument('--outdir', required=True)
    args = parser.parse_args()

    dfs = [prepare_hourly_data(pd.read_csv(f), y) for f, y in zip(args.inputs, args.years)]
    processed_df = pd.concat(dfs, ignore_index=True)
    os.makedirs(args.outdir, exist_ok=True)
    processed_df.to_csv(os.path.join(args.outdir, "traffic_hourly_patterns.csv"), index=False)
    plot_hourly_patterns(processed_df, args.outdir)

if __name__ == "__main__":
    run()