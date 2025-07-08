import argparse
import os
import pandas as pd
import sys
sys.path.append('../src/bin/traffic')
from traffic import load_yearly_data

def run():
    parser = argparse.ArgumentParser()
    parser.add_argument('--years', nargs='+', type=int, required=True)
    parser.add_argument('--data_folder', required=True)
    parser.add_argument('--output_folder', required=True)
    args = parser.parse_args()

    os.makedirs(args.output_folder, exist_ok=True)
    for year in args.years:
        df = load_yearly_data(year, args.data_folder)
        df.to_csv(os.path.join(args.output_folder, f"traffic_{year}.csv"), index=False)

if __name__ == "__main__":
    run()