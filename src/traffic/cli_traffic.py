
"""
CLI for traffic data processing and analysis.

This script provides a command-line interface to ingest, preprocess, assess quality,
analyze, extract hourly patterns, and visualize Berlin traffic data. It orchestrates
the workflow by calling the appropriate modules for each step.

Usage:
    python cli_traffic.py --base_dir /path/to/project <command> [options]

Commands:
    ingest      Ingest raw data for specified years.
    preprocess  Preprocess data for a given year.
    quality     Assess data quality for specified years.
    analyze     Analyze traffic data for three years.
    hourly      Analyze hourly patterns for three years.
    visualize   Visualize traffic data for three years.
"""

import argparse
import sys
import os

# Add the src directory to Python path to enable absolute imports
current_dir = os.path.dirname(os.path.abspath(__file__))
src_dir = os.path.dirname(current_dir)
if src_dir not in sys.path:
    sys.path.insert(0, src_dir)

# Use absolute imports instead of relative imports
from traffic.data_ingestion import run_data_ingestion
from traffic.preprocessing import run_preprocess
from traffic.quality_assessment import run_quality_assessment
from traffic.analysis import run_analysis
from traffic.hourly_patterns import run_hourly_patterns
from traffic.visualization import run_visualization

def main():

    """
    Parse CLI arguments and dispatch to the appropriate traffic data processing function.

    This function sets up argument parsing for all supported commands and
    invokes the corresponding workflow step based on user input.
    """
    parser = argparse.ArgumentParser(description="Traffic Data CLI")
    parser.add_argument('--base_dir', required=True, help="Base directory for all data and results")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Data ingestion
    parser_ingest = subparsers.add_parser("ingest", help="Ingest raw data")
    parser_ingest.add_argument('--years', nargs='+', type=int, required=True)

    # Preprocessing
    parser_preprocess = subparsers.add_parser("preprocess", help="Preprocess data")
    parser_preprocess.add_argument('--year', type=int, required=True)

    # Quality assessment
    parser_quality = subparsers.add_parser("quality", help="Assess data quality")
    parser_quality.add_argument('--years', nargs='+', type=int, required=True)

    # Analysis
    parser_analysis = subparsers.add_parser("analyze", help="Analyze traffic data")
    parser_analysis.add_argument('--years', nargs=3, type=int, required=True)

    # Hourly patterns
    parser_hourly = subparsers.add_parser("hourly", help="Analyze hourly patterns")
    parser_hourly.add_argument('--years', nargs=3, type=int, required=True)

    # Visualization
    parser_vis = subparsers.add_parser("visualize", help="Visualize traffic data")
    parser_vis.add_argument('--years', nargs=3, type=int, required=True)

    args = parser.parse_args()

    # Define all paths based on base_dir
    raw_dir = os.path.join(args.base_dir, "data/raw/traffic")
    processed_dir = os.path.join(args.base_dir, "data/processed/traffic")
    results_dir = os.path.join(args.base_dir, "results/traffic_eda")

    if args.command == "ingest":
        sys.argv = [
            "data_ingestion.py",
            "--years", *map(str, args.years),
            "--data_folder", raw_dir,
            "--output_folder", processed_dir
        ]
        run_data_ingestion()
    elif args.command == "preprocess":
        input_file = os.path.join(processed_dir, f"traffic_{args.year}.csv")
        output_file = os.path.join(processed_dir, f"traffic_{args.year}_clean.csv")
        sys.argv = [
            "preprocessing.py",
            "--input", input_file,
            "--output", output_file
        ]
        run_preprocess()
    elif args.command == "quality":
        plots_dir = os.path.join(results_dir, "plots")
        sys.argv = [
            "quality_assessment.py",
            "--years", *map(str, args.years),
            "--data_folder", processed_dir,
            "--output_folder", results_dir,
            "--plot_folder", plots_dir
        ]
        run_quality_assessment()
    elif args.command == "analyze":
        input_files = [os.path.join(processed_dir, f"traffic_{y}_clean.csv") for y in args.years]
        output_file = os.path.join(results_dir, "analysis.csv")
        sys.argv = [
            "analysis.py",
            "--inputs", *input_files,
            "--output", output_file
        ]
        run_analysis()
    elif args.command == "hourly":
        input_files = [os.path.join(processed_dir, f"traffic_{y}_clean.csv") for y in args.years]
        plots_dir = os.path.join(results_dir, "plots")
        sys.argv = [
            "hourly_patterns.py",
            "--inputs", *input_files,
            "--years", *map(str, args.years),
            "--outdir", results_dir,
            "--plotdir", plots_dir
        ]
        run_hourly_patterns()
    elif args.command == "visualize":
        input_files = [os.path.join(processed_dir, f"traffic_{y}_clean.csv") for y in args.years]
        plots_dir = os.path.join(results_dir, "plots")
        sys.argv = [
            "visualization.py",
            "--inputs", *input_files,
            "--years", *map(str, args.years),
            "--outdir", plots_dir
        ]
        run_visualization()
    else:
        parser.print_help()
        sys.exit(1)

if __name__ == "__main__":
    main()