"""
Simple CLI for Weather Data Analysis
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


def ensure_dirs(*dirs):
    """Create directories if they don't exist."""
    for dir_path in dirs:
        os.makedirs(dir_path, exist_ok=True)


def run_all(args):
    """Run complete analysis pipeline."""
    print("Running complete weather analysis...")

    plots_dir = os.path.join(args.results_dir, 'plots')
    ensure_dirs(args.processed_dir, args.results_dir, plots_dir)

    results = run_complete_weather_analysis(
        raw_data_dir=args.raw_dir,
        processed_data_dir=args.processed_dir,
        results_dir=args.results_dir,
        years=args.years
    )

    # Create all visualizations
    df_clean = load_and_clean_data(results['metadata']['processed_file'])
    create_all_visualizations(results, df_clean, plots_dir, args.years)

    print(f"Complete analysis finished! Results in: {args.results_dir}")


def run_preprocessing(args):
    """Run preprocessing only."""
    print("Preprocessing weather data...")

    ensure_dirs(args.processed_dir)

    merged_file = preprocess_weather_files(
        raw_data_dir=args.raw_dir,
        processed_data_dir=args.processed_dir,
        years=args.years
    )

    print(f"Preprocessing completed: {merged_file}")


def run_air_analysis(args):
    """Run air temperature and humidity analysis."""
    print("Analyzing air temperature and humidity...")

    plots_dir = os.path.join(args.results_dir, 'plots')
    ensure_dirs(args.results_dir, plots_dir)

    data_file = os.path.join(args.processed_dir, 'merged_weather_data.csv')

    if not os.path.exists(data_file):
        print(f"ERROR: Data file not found: {data_file}")
        print("Run preprocessing first!")
        return

    df_clean = load_and_clean_data(data_file)

    results = analyze_air_temperature_humidity(
        df=df_clean,
        results_dir=args.results_dir,
        years=args.years
    )

    # Create air-related plots
    plot_annual_air_analysis(df_clean, args.years, plots_dir)
    plot_monthly_air_trends(
        df_clean, results['monthly_temp'], results['monthly_humidity'], args.years, plots_dir)
    plot_air_anomaly_analysis(
        results['anomaly_results'], df_clean, args.years, plots_dir)
    plot_2021_temperature_rolling_anomalies(df_clean, plots_dir)

    print(f"Air analysis completed! Results in: {args.results_dir}")


def run_precipitation_analysis(args):
    """Run precipitation analysis."""
    print("Analyzing precipitation...")

    plots_dir = os.path.join(args.results_dir, 'plots')
    ensure_dirs(args.results_dir, plots_dir)

    data_file = os.path.join(args.processed_dir, 'merged_weather_data.csv')

    if not os.path.exists(data_file):
        print(f"ERROR: Data file not found: {data_file}")
        print("Run preprocessing first!")
        return

    df_clean = load_and_clean_data(data_file)

    results = analyze_precipitation(
        df=df_clean,
        results_dir=args.results_dir,
        years=args.years
    )

    # Create precipitation plots
    plot_precipitation_analysis(
        df_clean, results['monthly_precip'], args.years, plots_dir)
    plot_precipitation_anomalies(
        results['daily_precip'], results['anomaly_results'], args.years, plots_dir)

    print(
        f"Precipitation analysis completed! Results in: {args.results_dir}")


def run_wind_analysis(args):
    """Run wind speed analysis."""
    print("Analyzing wind speed...")

    plots_dir = os.path.join(args.results_dir, 'plots')
    ensure_dirs(args.results_dir, plots_dir)

    data_file = os.path.join(args.processed_dir, 'merged_weather_data.csv')

    if not os.path.exists(data_file):
        print(f"ERROR: Data file not found: {data_file}")
        print("Run preprocessing first!")
        return

    df_clean = load_and_clean_data(data_file)

    results = analyze_wind_speed(
        df=df_clean,
        results_dir=args.results_dir,
        years=args.years
    )

    # Create wind plots
    plot_wind_speed_analysis(
        df_clean, results['monthly_wind_speed'], results['wind_categories_pct'], args.years, plots_dir)
    plot_wind_speed_anomalies(
        results['daily_wind_speed'], results['anomaly_results'], args.years, plots_dir)

    print(f"Wind analysis completed! Results in: {args.results_dir}")


def main():
    parser = argparse.ArgumentParser(
        description='Simple Weather Data Analysis CLI')

    subparsers = parser.add_subparsers(
        dest='command', help='Available commands')

    # Common arguments
    common_parser = argparse.ArgumentParser(add_help=False)
    common_parser.add_argument('--years', nargs='+', type=int, default=[2018, 2021, 2024],
                               help='Years to analyze (default: 2018 2021 2024)')

    # All command - needs all 3 directories
    all_parser = subparsers.add_parser('all', parents=[common_parser],
                                       help='Run complete analysis pipeline')
    all_parser.add_argument('--raw-dir', required=True,
                            help='Directory containing raw weather data files')
    all_parser.add_argument('--processed-dir', required=True,
                            help='Directory for processed data files')
    all_parser.add_argument('--results-dir', required=True,
                            help='Directory for analysis results and plots')
    all_parser.set_defaults(func=run_all)

    # Preprocess command - needs raw and processed dirs
    preprocess_parser = subparsers.add_parser('preprocess', parents=[common_parser],
                                              help='Preprocess raw weather data')
    preprocess_parser.add_argument('--raw-dir', required=True,
                                   help='Directory containing raw weather data files')
    preprocess_parser.add_argument('--processed-dir', required=True,
                                   help='Directory for processed data files')
    preprocess_parser.set_defaults(func=run_preprocessing)

    # Air analysis command - needs processed and results dirs
    air_parser = subparsers.add_parser('air', parents=[common_parser],
                                       help='Analyze air temperature and humidity')
    air_parser.add_argument('--processed-dir', required=True,
                            help='Directory containing processed data files')
    air_parser.add_argument('--results-dir', required=True,
                            help='Directory for analysis results and plots')
    air_parser.set_defaults(func=run_air_analysis)

    # Precipitation analysis command - needs processed and results dirs
    precip_parser = subparsers.add_parser('precipitation', parents=[common_parser],
                                          help='Analyze precipitation data')
    precip_parser.add_argument('--processed-dir', required=True,
                               help='Directory containing processed data files')
    precip_parser.add_argument('--results-dir', required=True,
                               help='Directory for analysis results and plots')
    precip_parser.set_defaults(func=run_precipitation_analysis)

    # Wind analysis command - needs processed and results dirs
    wind_parser = subparsers.add_parser('wind', parents=[common_parser],
                                        help='Analyze wind speed data')
    wind_parser.add_argument('--processed-dir', required=True,
                             help='Directory containing processed data files')
    wind_parser.add_argument('--results-dir', required=True,
                             help='Directory for analysis results and plots')
    wind_parser.set_defaults(func=run_wind_analysis)

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    # Validate directories that should exist
    if hasattr(args, 'raw_dir') and not os.path.exists(args.raw_dir):
        print(f"ERROR: Raw data directory does not exist: {args.raw_dir}")
        sys.exit(1)

    if hasattr(args, 'processed_dir') and args.command != 'preprocess' and not os.path.exists(args.processed_dir):
        print(
            f"ERROR: Processed data directory does not exist: {args.processed_dir}")
        sys.exit(1)

    try:
        args.func(args)
    except Exception as e:
        print(f"ERROR: {str(e)}")
        sys.exit(1)


if __name__ == '__main__':
    main()
