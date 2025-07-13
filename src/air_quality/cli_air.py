#!/usr/bin/env python3
"""
Command Line Interface for Air Quality Data Analysis

This script provides a command-line interface for running air quality data analysis
with different subcommands for each analysis step.
"""
import argparse
import os
import sys
from pathlib import Path

from .preprocessing import (
    get_file_list,
    create_master_dataset,
    preprocess_data
)
from .analysis import (
    assess_data_quality,
    create_summary_statistics,
    generate_summary_report
)
from .visualization import (
    plot_pollutant_comparison,
    plot_seasonal_patterns,
    plot_hourly_patterns,
    analyze_correlations
)

def setup_directories(base_dir):
    """
    Set up default directory structure relative to base directory.
    """
    dirs = {
        'raw_data': Path(base_dir) / 'data' / 'raw' / 'air_quality',
        'processed_data': Path(base_dir) / 'data' / 'processed' / 'air_quality',
        'results': Path(base_dir) / 'results' / 'air_quality_eda',
        'plots': Path(base_dir) / 'results' / 'air_quality_eda' / 'plots'
    }
    for dir_path in dirs.values():
        os.makedirs(dir_path, exist_ok=True)
    return dirs

def cmd_preprocess(args):
    print(f"🔄 Preprocessing air quality data...")
    files = get_file_list(Path(args.raw_data_dir))
    master_df = create_master_dataset(files)
    processed_df = preprocess_data(master_df)
    output_file = Path(args.processed_data_dir) / 'processed_air_quality_data.csv'
    processed_df.to_csv(output_file, index=False)
    print(f"✅ Preprocessing completed. Processed file: {output_file}")

def cmd_analyze(args):
    print(f"📊 Analyzing air quality data...")
    processed_df = preprocess_data(create_master_dataset(get_file_list(Path(args.raw_data_dir))))
    quality_metrics = assess_data_quality(processed_df)
    summary_stats = create_summary_statistics(processed_df)
    summary_file = Path(args.results_dir) / 'summary_statistics.csv'
    summary_stats.to_csv(summary_file, index=False)
    report_file = Path(args.results_dir) / 'analysis_summary_report.md'
    generate_summary_report(processed_df, quality_metrics, report_file)
    print(f"✅ Analysis completed. Summary and report saved to: {args.results_dir}")

def cmd_visualize(args):
    print(f"🎨 Creating air quality visualizations...")
    processed_df = preprocess_data(create_master_dataset(get_file_list(Path(args.raw_data_dir))))
    plot_dir = Path(args.output_dir)
    plot_pollutant_comparison(processed_df, plot_dir)
    plot_seasonal_patterns(processed_df, plot_dir)
    plot_hourly_patterns(processed_df, plot_dir)
    analyze_correlations(processed_df, plot_dir)
    print(f"✅ Plots saved to: {plot_dir}")

def main():
    parser = argparse.ArgumentParser(
        description='Air Quality Data Analysis CLI',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python cli_air.py preprocess --raw-data-dir data/raw/air_quality --processed-data-dir data/processed/air_quality
  python cli_air.py analyze --raw-data-dir data/raw/air_quality --results-dir results/air_quality
  python cli_air.py visualize --raw-data-dir data/raw/air_quality --output-dir results/air_quality/plots
        """
    )
    parser.add_argument('--base-dir', type=str, default='.', help='Base project directory (default: current directory)')
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    preprocess_parser = subparsers.add_parser('preprocess', help='Preprocess raw air quality data files')
    preprocess_parser.add_argument('--raw-data-dir', type=str, required=True, help='Directory containing raw air quality data files')
    preprocess_parser.add_argument('--processed-data-dir', type=str, required=True, help='Directory to save processed data files')
    preprocess_parser.set_defaults(func=cmd_preprocess)
    analyze_parser = subparsers.add_parser('analyze', help='Analyze air quality data')
    analyze_parser.add_argument('--raw-data-dir', type=str, required=True, help='Directory containing raw air quality data files')
    analyze_parser.add_argument('--results-dir', type=str, required=True, help='Directory to save analysis results')
    analyze_parser.set_defaults(func=cmd_analyze)
    visualize_parser = subparsers.add_parser('visualize', help='Create air quality visualizations')
    visualize_parser.add_argument('--raw-data-dir', type=str, required=True, help='Directory containing raw air quality data files')
    visualize_parser.add_argument('--output-dir', type=str, required=True, help='Directory to save plot files')
    visualize_parser.set_defaults(func=cmd_visualize)
    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        sys.exit(1)
    try:
        args.func(args)
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        sys.exit(1)

if __name__ == '__main__':
    main()
