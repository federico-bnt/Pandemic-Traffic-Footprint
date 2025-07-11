#!/usr/bin/env python3
"""
Command Line Interface for Weather Data Analysis

This script provides a command-line interface for running weather data analysis
with different subcommands for each analysis step.
"""

import argparse
import os
import sys
from analysis_blocks import (
    preprocess_weather_files,
    load_and_clean_data,
    analyze_air_temperature_humidity,
    analyze_precipitation,
    analyze_wind_speed,
    run_complete_weather_analysis
)
from visualizations import (
    create_all_visualizations,
    plot_annual_air_analysis,
    plot_monthly_air_trends,
    plot_air_anomaly_analysis,
    plot_2021_temperature_rolling_anomalies,
    plot_precipitation_analysis,
    plot_precipitation_anomalies,
    plot_wind_speed_analysis,
    plot_wind_speed_anomalies
)


def setup_directories(base_dir):
    """
    Set up default directory structure relative to base directory.

    Parameters
    ----------
    base_dir : str
        Base project directory

    Returns
    -------
    dict
        Dictionary with directory paths
    """
    dirs = {
        'raw_data': os.path.join(base_dir, 'data', 'raw', 'weather'),
        'processed_data': os.path.join(base_dir, 'data', 'processed', 'weather'),
        'results': os.path.join(base_dir, 'results', 'weather'),
        'plots': os.path.join(base_dir, 'results', 'weather', 'plots')
    }

    # Create directories if they don't exist
    for dir_path in dirs.values():
        os.makedirs(dir_path, exist_ok=True)

    return dirs


def cmd_preprocess(args):
    """Handle the preprocess subcommand."""
    print(f"🔄 Preprocessing weather data...")
    print(f"   Raw data directory: {args.raw_data_dir}")
    print(f"   Processed data directory: {args.processed_data_dir}")
    print(f"   Years: {args.years}")

    merged_file = preprocess_weather_files(
        raw_data_dir=args.raw_data_dir,
        processed_data_dir=args.processed_data_dir,
        years=args.years
    )

    print(f"✅ Preprocessing completed. Merged file: {merged_file}")


def cmd_analyze_air(args):
    """Handle the analyze-air subcommand."""
    print(f"🌡️ Analyzing air temperature and humidity...")
    print(f"   Data file: {args.data_file}")
    print(f"   Results directory: {args.results_dir}")
    print(f"   Years: {args.years}")

    # Load and clean data
    df_clean = load_and_clean_data(args.data_file)

    # Run analysis
    results = analyze_air_temperature_humidity(
        df=df_clean,
        results_dir=args.results_dir,
        years=args.years
    )

    # Create visualizations if requested
    if args.create_plots:

        plot_dir = os.path.join(args.results_dir, 'plots')

        # Create all air-related plots
        plot_annual_air_analysis(df_clean, args.years, plot_dir)
        plot_monthly_air_trends(
            df_clean, results['monthly_temp'], results['monthly_humidity'], args.years, plot_dir)
        plot_air_anomaly_analysis(
            results['anomaly_results'], df_clean, args.years, plot_dir)

        # Create rolling anomaly plots for each year
        plot_2021_temperature_rolling_anomalies(df_clean, plot_dir)

        print(f"📊 Plots saved to: {plot_dir}")

    print(f"✅ Air temperature and humidity analysis completed")


def cmd_analyze_precipitation(args):
    """Handle the analyze-precipitation subcommand."""
    print(f"🌧️ Analyzing precipitation...")
    print(f"   Data file: {args.data_file}")
    print(f"   Results directory: {args.results_dir}")
    print(f"   Years: {args.years}")

    # Load and clean data
    df_clean = load_and_clean_data(args.data_file)

    # Run analysis
    results = analyze_precipitation(
        df=df_clean,
        results_dir=args.results_dir,
        years=args.years
    )

    # Create visualizations if requested
    if args.create_plots:
        plot_dir = os.path.join(args.results_dir, 'plots')
        plot_precipitation_analysis(
            df_clean, results['monthly_precip'], args.years, plot_dir)
        plot_precipitation_anomalies(
            results['daily_precip'], results['anomaly_results'], args.years, plot_dir)
        print(f"📊 Plots saved to: {plot_dir}")

    print(f"✅ Precipitation analysis completed")


def cmd_analyze_wind(args):
    """Handle the analyze-wind subcommand."""
    print(f"💨 Analyzing wind speed...")
    print(f"   Data file: {args.data_file}")
    print(f"   Results directory: {args.results_dir}")
    print(f"   Years: {args.years}")

    # Load and clean data
    df_clean = load_and_clean_data(args.data_file)

    # Run analysis
    results = analyze_wind_speed(
        df=df_clean,
        results_dir=args.results_dir,
        years=args.years
    )

    # Create visualizations if requested
    if args.create_plots:

        plot_dir = os.path.join(args.results_dir, 'plots')
        plot_wind_speed_analysis(
            df_clean, results['monthly_wind_speed'], results['wind_categories_pct'], args.years, plot_dir)
        plot_wind_speed_anomalies(
            results['daily_wind_speed'], results['anomaly_results'], args.years, plot_dir)
        print(f"📊 Plots saved to: {plot_dir}")

    print(f"✅ Wind speed analysis completed")


def cmd_run_complete(args):
    """Handle the run-complete subcommand."""
    print(f"🚀 Running complete weather analysis pipeline...")
    print(f"   Raw data directory: {args.raw_data_dir}")
    print(f"   Processed data directory: {args.processed_data_dir}")
    print(f"   Results directory: {args.results_dir}")
    print(f"   Years: {args.years}")

    # Run complete analysis
    results = run_complete_weather_analysis(
        raw_data_dir=args.raw_data_dir,
        processed_data_dir=args.processed_data_dir,
        results_dir=args.results_dir,
        years=args.years
    )

    # Create visualizations if requested
    if args.create_plots:
        plot_dir = os.path.join(args.results_dir, 'plots')
        df_clean = load_and_clean_data(results['metadata']['processed_file'])
        create_all_visualizations(results, df_clean, plot_dir, args.years)
        print(f"📊 All plots saved to: {plot_dir}")

    print(f"✅ Complete weather analysis pipeline finished!")


def cmd_create_plots(args):
    """Handle the create-plots subcommand."""
    print(f"🎨 Creating visualization plots...")
    print(f"   Data file: {args.data_file}")
    print(f"   Results directory: {args.results_dir}")
    print(f"   Output directory: {args.output_dir}")
    print(f"   Years: {args.years}")

    # Load data
    df_clean = load_and_clean_data(args.data_file)

    # Run analyses to get results for plotting
    air_results = analyze_air_temperature_humidity(
        df_clean, args.results_dir, args.years)
    precip_results = analyze_precipitation(
        df_clean, args.results_dir, args.years)
    wind_results = analyze_wind_speed(df_clean, args.results_dir, args.years)

    # Combine results
    analysis_results = {
        'air_temperature_humidity': air_results,
        'precipitation': precip_results,
        'wind_speed': wind_results
    }

    # Create all visualizations
    create_all_visualizations(
        analysis_results, df_clean, args.output_dir, args.years)

    print(f"✅ All visualization plots created!")


def main():
    """Main CLI function."""
    parser = argparse.ArgumentParser(
        description='Weather Data Analysis CLI',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Run complete analysis pipeline
  python cli.py run-complete --base-dir /path/to/project --years 2018 2021 2024 --create-plots

  # Just preprocess data
  python cli.py preprocess --raw-data-dir data/raw/weather --processed-data-dir data/processed/weather

  # Analyze air temperature and humidity only
  python cli.py analyze-air --data-file data/processed/weather/merged_weather_data.csv --results-dir results/weather --create-plots

  # Create plots only (assumes analysis already done)
  python cli.py create-plots --data-file data/processed/weather/merged_weather_data.csv --results-dir results/weather --output-dir results/weather/plots
        """
    )

    # Global arguments
    parser.add_argument('--years', nargs='+', type=int, default=[2018, 2021, 2024],
                        help='Years to analyze (default: 2018 2021 2024)')
    parser.add_argument('--base-dir', type=str, default='.',
                        help='Base project directory (default: current directory)')

    # Create subparsers
    subparsers = parser.add_subparsers(
        dest='command', help='Available commands')

    # Preprocess command
    preprocess_parser = subparsers.add_parser(
        'preprocess', help='Preprocess raw weather data files')
    preprocess_parser.add_argument('--raw-data-dir', type=str, required=True,
                                   help='Directory containing raw weather data files')
    preprocess_parser.add_argument('--processed-data-dir', type=str, required=True,
                                   help='Directory to save processed data files')
    preprocess_parser.set_defaults(func=cmd_preprocess)

    # Analyze air command
    air_parser = subparsers.add_parser(
        'analyze-air', help='Analyze air temperature and humidity')
    air_parser.add_argument('--data-file', type=str, required=True,
                            help='Path to merged weather data CSV file')
    air_parser.add_argument('--results-dir', type=str, required=True,
                            help='Directory to save analysis results')
    air_parser.add_argument('--create-plots', action='store_true',
                            help='Create visualization plots')
    air_parser.set_defaults(func=cmd_analyze_air)

    # Analyze precipitation command
    precip_parser = subparsers.add_parser(
        'analyze-precipitation', help='Analyze precipitation data')
    precip_parser.add_argument('--data-file', type=str, required=True,
                               help='Path to merged weather data CSV file')
    precip_parser.add_argument('--results-dir', type=str, required=True,
                               help='Directory to save analysis results')
    precip_parser.add_argument('--create-plots', action='store_true',
                               help='Create visualization plots')
    precip_parser.set_defaults(func=cmd_analyze_precipitation)

    # Analyze wind command
    wind_parser = subparsers.add_parser(
        'analyze-wind', help='Analyze wind speed data')
    wind_parser.add_argument('--data-file', type=str, required=True,
                             help='Path to merged weather data CSV file')
    wind_parser.add_argument('--results-dir', type=str, required=True,
                             help='Directory to save analysis results')
    wind_parser.add_argument('--create-plots', action='store_true',
                             help='Create visualization plots')
    wind_parser.set_defaults(func=cmd_analyze_wind)

    # Run complete analysis command
    complete_parser = subparsers.add_parser(
        'run-complete', help='Run complete weather analysis pipeline')
    complete_parser.add_argument('--raw-data-dir', type=str,
                                 help='Directory containing raw weather data files (default: auto-detect from base-dir)')
    complete_parser.add_argument('--processed-data-dir', type=str,
                                 help='Directory to save processed data files (default: auto-detect from base-dir)')
    complete_parser.add_argument('--results-dir', type=str,
                                 help='Directory to save analysis results (default: auto-detect from base-dir)')
    complete_parser.add_argument('--create-plots', action='store_true',
                                 help='Create visualization plots')
    complete_parser.set_defaults(func=cmd_run_complete)

    # Create plots command
    plots_parser = subparsers.add_parser(
        'create-plots', help='Create visualization plots only')
    plots_parser.add_argument('--data-file', type=str, required=True,
                              help='Path to merged weather data CSV file')
    plots_parser.add_argument('--results-dir', type=str, required=True,
                              help='Directory containing analysis results')
    plots_parser.add_argument('--output-dir', type=str, required=True,
                              help='Directory to save plot files')
    plots_parser.set_defaults(func=cmd_create_plots)

    # Parse arguments
    args = parser.parse_args()

    # If no command specified, show help
    if not args.command:
        parser.print_help()
        sys.exit(1)

    # Set up directories for run-complete command if not specified
    if args.command == 'run-complete':
        dirs = setup_directories(args.base_dir)
        if not args.raw_data_dir:
            args.raw_data_dir = dirs['raw_data']
        if not args.processed_data_dir:
            args.processed_data_dir = dirs['processed_data']
        if not args.results_dir:
            args.results_dir = dirs['results']

    # Validate that directories/files exist
    if hasattr(args, 'raw_data_dir') and args.raw_data_dir and not os.path.exists(args.raw_data_dir):
        print(
            f"❌ Error: Raw data directory does not exist: {args.raw_data_dir}")
        sys.exit(1)

    if hasattr(args, 'data_file') and args.data_file and not os.path.exists(args.data_file):
        print(f"❌ Error: Data file does not exist: {args.data_file}")
        sys.exit(1)

    try:
        # Call the appropriate function
        args.func(args)
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        sys.exit(1)


if __name__ == '__main__':
    main()
