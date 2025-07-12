"""
High-level analysis functions for weather data analysis.

This module contains reusable functions for each analysis step that can be called
from command line or workflow managers like Snakemake.
"""
# Import your existing helper functions
import pandas as pd
import os

from file_preprocessing import preprocess_weather_data, merge_csvs_on_column
from data_preprocessing import clean_dataframe, add_covid_period
from data_statistics import (
    get_annual_stats, get_monthly_stats, add_season, get_seasonal_stats,
    get_monthly_differences, get_year_over_year_changes
)
from data_anomaly_detection import (
    anomaly_detection_summary, rolling_anomaly_highlight, seasonal_anomaly_detection
)
from data_statistical_testing import (
    print_t_and_cohens_results, get_yearly_dataframes, define_comparisons,
    run_all_t_and_cohens, save_summary
)
from wind_speed_category import (
    add_wind_category, wind_category_distribution, wind_event_stats
)


def preprocess_weather_files(raw_data_dir, processed_data_dir, years=None):
    """
    Preprocess all weather data files and merge them.

    Parameters
    ----------
    raw_data_dir : str
        Path to directory containing raw weather data files
    processed_data_dir : str
        Path to directory where processed files will be saved
    years : list, optional
        Years to include in analysis (default: ['2018', '2021', '2024'])

    Returns
    -------
    str
        Path to the merged weather data file
    """

    # Ensure output directory exists
    os.makedirs(processed_data_dir, exist_ok=True)

    # Define file mappings
    file_configs = [
        {
            'input': 'produkt_air_temperature_399_akt.txt',
            'output': 'filtered_air_temperature.csv',
            'mapping': {
                "MESS_DATUM": "MEASUREMENT_DATE",
                "LUFTTEMPERATUR": "AIR_TEMPERATURE",
                "REL_FEUCHTE": "RELATIVE_HUMIDITY"
            }
        },
        {
            'input': 'produkt_precipitation_399_akt.txt',
            'output': 'filtered_precipitation.csv',
            'mapping': {
                "MESS_DATUM": "MEASUREMENT_DATE",
                "NIEDERSCHLAGSHOEHE": "PRECIPITATION_HEIGHT"
            }
        },
        {
            'input': 'produkt_wind_399_akt.txt',
            'output': 'filtered_wind.csv',
            'mapping': {
                "MESS_DATUM": "MEASUREMENT_DATE",
                "WINDGESCHWINDIGKEIT": "WIND_SPEED",
                "WINDRICHTUNG": "WIND_DIRECTION"
            }
        }
    ]

    processed_files = []

    # Process each file
    for config in file_configs:
        input_path = os.path.join(raw_data_dir, config['input'])
        output_path = os.path.join(processed_data_dir, config['output'])

        preprocess_weather_data(
            input_path=input_path,
            output_path=output_path,
            column_mapping=config['mapping']
        )
        processed_files.append(output_path)

    # Merge all processed files
    merged_data = merge_csvs_on_column(
        processed_files, on_column='MEASUREMENT_DATE', how='inner')
    merged_output = os.path.join(processed_data_dir, 'merged_weather_data.csv')
    merged_data.to_csv(merged_output, index=False)

    print(f"✅ Merged weather data saved to: {merged_output}")
    return merged_output


def load_and_clean_data(merged_file_path, columns_to_clean=None):
    """
    Load merged weather data and perform cleaning operations.

    Parameters
    ----------
    merged_file_path : str
        Path to merged weather data CSV file
    columns_to_clean : list, optional
        List of columns to clean (default: standard weather columns)

    Returns
    -------
    pd.DataFrame
        Cleaned dataframe with additional features
    """
    if columns_to_clean is None:
        columns_to_clean = ['RELATIVE_HUMIDITY',
                            'AIR_TEMPERATURE', 'WIND_SPEED', 'PRECIPITATION_HEIGHT']

    # Load data
    df = pd.read_csv(merged_file_path)

    # Clean and add features
    df_clean = clean_dataframe(df, columns_to_clean=columns_to_clean)
    df_clean = add_covid_period(df_clean)
    df_clean = add_season(df_clean)

    print(f"✅ Data loaded and cleaned. Shape: {df_clean.shape}")
    return df_clean


def analyze_air_temperature_humidity(df, results_dir, years=None):
    """
    Perform comprehensive analysis of air temperature and humidity.

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned weather dataframe
    results_dir : str
        Directory to save analysis results
    years : list, optional
        Years to analyze (default: [2018, 2021, 2024])

    Returns
    -------
    dict
        Dictionary containing analysis results
    """
    if years is None:
        years = [2018, 2021, 2024]

    columns = ['AIR_TEMPERATURE', 'RELATIVE_HUMIDITY']

    # Ensure results directory exists
    os.makedirs(results_dir, exist_ok=True)

    results = {}

    # Annual statistics
    annual_stats = get_annual_stats(df, columns)
    results['annual_stats'] = annual_stats

    # Monthly statistics
    monthly_temp = get_monthly_stats(df, 'AIR_TEMPERATURE')
    monthly_humidity = get_monthly_stats(df, 'RELATIVE_HUMIDITY')
    results['monthly_temp'] = monthly_temp
    results['monthly_humidity'] = monthly_humidity

    # Seasonal statistics
    seasonal_stats = get_seasonal_stats(df, columns)
    results['seasonal_stats'] = seasonal_stats

    # Daily temperature data for rolling anomaly plots
    daily_temp = df.groupby(['year', 'month', 'day'])[
        'AIR_TEMPERATURE'].mean().reset_index()
    daily_temp['date'] = pd.to_datetime(daily_temp[['year', 'month', 'day']])
    results['daily_temp'] = daily_temp

    # Year-over-year changes
    annual_temperature = df.groupby('year')['AIR_TEMPERATURE'].mean()
    annual_humidity = df.groupby('year')['RELATIVE_HUMIDITY'].mean()

    year_pairs = {
        '2018 to 2021': (2018, 2021),
        '2021 to 2024': (2021, 2024),
        '2018 to 2024': (2018, 2024)
    }

    temp_changes = get_year_over_year_changes(
        annual_temperature.to_dict(), year_pairs)
    humidity_changes = get_year_over_year_changes(
        annual_humidity.to_dict(), year_pairs)

    results['temp_changes'] = temp_changes
    results['humidity_changes'] = humidity_changes

    # Anomaly detection
    anomaly_results = anomaly_detection_summary(df, columns, years)
    results['anomaly_results'] = anomaly_results

    # Statistical testing
    year_labels = {
        2018: "2018 (Pre-COVID)",
        2021: "2021 (During COVID)",
        2024: "2024 (Post-COVID)"
    }

    year_dfs = get_yearly_dataframes(df, years)
    comparisons = define_comparisons(year_dfs, year_labels)
    all_results = run_all_t_and_cohens(comparisons, columns)

    # Save statistical summary
    summary_df = pd.DataFrame(all_results)
    save_summary(summary_df, 'air_temperature_humidity')

    results['statistical_tests'] = all_results

    print(f"✅ Air temperature and humidity analysis completed")
    return results


def analyze_precipitation(df, results_dir, years=None):
    """
    Perform comprehensive analysis of precipitation data.

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned weather dataframe
    results_dir : str
        Directory to save analysis results
    years : list, optional
        Years to analyze (default: [2018, 2021, 2024])

    Returns
    -------
    dict
        Dictionary containing analysis results
    """
    if years is None:
        years = [2018, 2021, 2024]

    columns = ['PRECIPITATION_HEIGHT']

    # Ensure results directory exists
    os.makedirs(results_dir, exist_ok=True)

    results = {}

    # Annual statistics
    annual_stats = get_annual_stats(df, columns)
    annual_precip = df.groupby('year')['PRECIPITATION_HEIGHT'].mean()
    results['annual_stats'] = annual_stats
    results['annual_precip'] = annual_precip

    # Monthly statistics
    monthly_precip = get_monthly_stats(df, 'PRECIPITATION_HEIGHT')
    results['monthly_precip'] = monthly_precip

    # Seasonal statistics
    seasonal_stats = get_seasonal_stats(df, columns)
    results['seasonal_stats'] = seasonal_stats

    # Year-over-year changes
    year_pairs = {
        '2018 to 2021': (2018, 2021),
        '2021 to 2024': (2021, 2024),
        '2018 to 2024': (2018, 2024)
    }

    precip_changes = get_year_over_year_changes(
        annual_precip.to_dict(), year_pairs)
    results['precip_changes'] = precip_changes

    # Seasonal anomaly detection
    daily_precip, anomaly_results = seasonal_anomaly_detection(df)
    results['daily_precip'] = daily_precip
    results['anomaly_results'] = anomaly_results

    # Statistical testing
    year_labels = {
        2018: "2018 (Pre-COVID)",
        2021: "2021 (During COVID)",
        2024: "2024 (Post-COVID)"
    }

    year_dfs = get_yearly_dataframes(df, years)
    comparisons = define_comparisons(year_dfs, year_labels)
    all_results = run_all_t_and_cohens(comparisons, columns)

    # Save statistical summary
    summary_df = pd.DataFrame(all_results)
    save_summary(summary_df, 'precipitation_height')

    results['statistical_tests'] = all_results

    print(f"✅ Precipitation analysis completed")
    return results


def analyze_wind_speed(df, results_dir, years=None):
    """
    Perform comprehensive analysis of wind speed data.

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned weather dataframe
    results_dir : str
        Directory to save analysis results
    years : list, optional
        Years to analyze (default: [2018, 2021, 2024])

    Returns
    -------
    dict
        Dictionary containing analysis results
    """
    if years is None:
        years = [2018, 2021, 2024]

    columns = ['WIND_SPEED']

    # Ensure results directory exists
    os.makedirs(results_dir, exist_ok=True)

    results = {}

    # Add wind categories
    df_wind = add_wind_category(df)

    # Annual statistics
    annual_stats = get_annual_stats(df, columns)
    annual_wind_speed = df.groupby('year')['WIND_SPEED'].mean()
    results['annual_stats'] = annual_stats
    results['annual_wind_speed'] = annual_wind_speed

    # Monthly statistics
    monthly_wind_speed = get_monthly_stats(df, 'WIND_SPEED')
    results['monthly_wind_speed'] = monthly_wind_speed

    # Seasonal statistics
    seasonal_stats = get_seasonal_stats(df, columns)
    results['seasonal_stats'] = seasonal_stats

    # Year-over-year changes
    year_pairs = {
        '2018 to 2021': (2018, 2021),
        '2021 to 2024': (2021, 2024),
        '2018 to 2024': (2018, 2024)
    }

    wind_changes = get_year_over_year_changes(
        annual_wind_speed.to_dict(), year_pairs)
    results['wind_changes'] = wind_changes

    # Wind category analysis
    wind_categories_counts, wind_categories_pct = wind_category_distribution(
        df_wind)
    results['wind_categories_counts'] = wind_categories_counts
    results['wind_categories_pct'] = wind_categories_pct

    # High wind events
    high_wind_threshold = 6.0
    very_high_wind_threshold = 10.0

    high_events, high_pct = wind_event_stats(df_wind, high_wind_threshold)
    very_high_events, very_high_pct = wind_event_stats(
        df_wind, very_high_wind_threshold)

    results['high_wind_events'] = {
        'events': high_events, 'percentages': high_pct}
    results['very_high_wind_events'] = {
        'events': very_high_events, 'percentages': very_high_pct}

    # Seasonal anomaly detection
    daily_wind_speed, anomaly_results = seasonal_anomaly_detection(
        df, value_col='WIND_SPEED')
    results['daily_wind_speed'] = daily_wind_speed
    results['anomaly_results'] = anomaly_results

    # Statistical testing
    year_labels = {
        2018: "2018 (Pre-COVID)",
        2021: "2021 (During COVID)",
        2024: "2024 (Post-COVID)"
    }

    year_dfs = get_yearly_dataframes(df, years)
    comparisons = define_comparisons(year_dfs, year_labels)
    all_results = run_all_t_and_cohens(comparisons, columns)

    # Save statistical summary
    summary_df = pd.DataFrame(all_results)
    save_summary(summary_df, 'wind_speed')

    results['statistical_tests'] = all_results

    print(f"✅ Wind speed analysis completed")
    return results


def run_complete_weather_analysis(raw_data_dir, processed_data_dir, results_dir, years=None):
    """
    Run the complete weather data analysis pipeline.

    Parameters
    ----------
    raw_data_dir : str
        Path to directory containing raw weather data files
    processed_data_dir : str
        Path to directory where processed files will be saved
    results_dir : str
        Directory to save analysis results
    years : list, optional
        Years to analyze (default: [2018, 2021, 2024])

    Returns
    -------
    dict
        Dictionary containing all analysis results
    """
    if years is None:
        years = [2018, 2021, 2024]

    print("🚀 Starting complete weather analysis pipeline...")

    # Step 1: Preprocess data
    merged_file = preprocess_weather_files(
        raw_data_dir, processed_data_dir, years)

    # Step 2: Load and clean data
    df_clean = load_and_clean_data(merged_file)

    # Step 3: Run all analyses
    air_results = analyze_air_temperature_humidity(
        df_clean, results_dir, years)
    precip_results = analyze_precipitation(df_clean, results_dir, years)
    wind_results = analyze_wind_speed(df_clean, results_dir, years)

    # Combine all results
    complete_results = {
        'air_temperature_humidity': air_results,
        'precipitation': precip_results,
        'wind_speed': wind_results,
        'metadata': {
            'years_analyzed': years,
            'data_shape': df_clean.shape,
            'processed_file': merged_file
        }
    }

    print("✅ Complete weather analysis pipeline finished!")
    return complete_results
