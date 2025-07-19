"""
Traffic data visualization script.

This script generates trend and speed plots for key traffic attributes
across three years and saves the figures.
"""
import argparse
import pandas as pd
import matplotlib.pyplot as plt
import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../src')))
from traffic.traffic import plot_attribute_trend

def run_visualization():
    """
    Visualize traffic data trends and speeds.

    Loads cleaned data for three years and generates comparative plots
    for key traffic attributes.
    """
    parser = argparse.ArgumentParser()
    parser.add_argument('--inputs', nargs=3, required=True)
    parser.add_argument('--years', nargs=3, type=int, required=True)
    parser.add_argument('--outdir', required=True)
    args = parser.parse_args()

    # Validate input files exist
    for input_file in args.inputs:
        if not os.path.exists(input_file):
            raise FileNotFoundError(f"Input file not found: {input_file}")

    attrs = [
        ('q_kfz_det_hr', 'v_kfz_det_hr', 'motor_vehicles_trend_speed.png'),
        ('q_pkw_det_hr', 'v_pkw_det_hr', 'PassengerCars_trend_speed.png'),
        ('q_lkw_det_hr', 'v_lkw_det_hr', 'TotalTrucks_trend_speed.png')
    ]
    
    os.makedirs(args.outdir, exist_ok=True)
    
    try:
        print(f"Loading data for visualization...")
        dataframes = {year: pd.read_csv(f) for year, f in zip(args.years, args.inputs)}
        print("Data loaded successfully")
        
        for q_attr, v_attr, fname in attrs:
            # Check if required columns exist in all dataframes
            missing_cols = []
            for year, df in dataframes.items():
                if q_attr not in df.columns:
                    missing_cols.append(f"{q_attr} in {year}")
                if v_attr not in df.columns:
                    missing_cols.append(f"{v_attr} in {year}")
            
            if missing_cols:
                print(f"Warning: Skipping {fname} due to missing columns: {missing_cols}")
                continue
                
            try:
                fig, axes = plt.subplots(1, 2, figsize=(16, 6))
                plt.sca(axes[0])
                plot_attribute_trend(q_attr, dataframes, args.years)
                axes[0].set_title(f"{q_attr} (Monthly Trend)", fontsize=14)
                plt.sca(axes[1])
                plot_attribute_trend(v_attr, dataframes, args.years)
                axes[1].set_title(f"{v_attr} (Average Speed)", fontsize=14)
                plt.tight_layout()
                
                output_path = os.path.join(args.outdir, fname)
                fig.savefig(output_path)
                plt.close()
                print(f"Generated plot: {output_path}")
                
            except Exception as e:
                print(f"Error generating plot {fname}: {e}")
                continue
        
        print("Visualization completed successfully")
        
    except Exception as e:
        print(f"Error during visualization: {e}")
        raise

if __name__ == "__main__":
    run_visualization()