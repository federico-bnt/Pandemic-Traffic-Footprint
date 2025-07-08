import argparse
import pandas as pd
import matplotlib.pyplot as plt
import os

def run():
    parser = argparse.ArgumentParser()
    parser.add_argument('--inputs', nargs=3, required=True)
    parser.add_argument('--years', nargs=3, type=int, required=True)
    parser.add_argument('--outdir', required=True)
    args = parser.parse_args()

    os.makedirs(args.outdir, exist_ok=True)
    monthly_avg_qualitaet = {}
    for f, year in zip(args.inputs, args.years):
        df = pd.read_csv(f)
        if 'qualitaet' in df.columns:
            monthly_avg_qualitaet[year] = df.groupby('month')['qualitaet'].mean()
    plt.figure(figsize=(12, 6))
    for year, monthly_data in monthly_avg_qualitaet.items():
        plt.plot(monthly_data.index, monthly_data.values, marker='o', label=f"{year}")
    plt.title("Monthly Trend of 'qualitaet' per Year", fontsize=16)
    plt.xlabel("Month")
    plt.ylabel("Average 'qualitaet'")
    plt.xticks(range(1, 13))
    plt.legend(title="Year")
    plt.grid(alpha=0.5)
    plt.tight_layout()
    plt.savefig(os.path.join(args.outdir, "Dataset_quality.png"))
    plt.close()

if __name__ == "__main__":
    run()