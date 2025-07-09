"""
preprocessing.py
Module for data loading, cleaning, and transformation functions for air quality EDA.
"""
import pandas as pd
from pathlib import Path
from typing import List
import logging

def load_csv_file(file_path: Path) -> pd.DataFrame:
    """
    Load a CSV file with Berlin air quality data, extracting metadata and parsing columns.
    Args:
        file_path: Path to the CSV file.
    Returns:
        DataFrame with datetime and station columns, plus metadata in attrs.
    """
    try:
        with open(file_path, encoding='utf-8') as f:
            lines = [next(f) for _ in range(4)]
        stations = lines[0].strip().split(';')[1:]
        pollutant = lines[1].strip().split(';')[1]
        unit = lines[2].strip().split(';')[1]
        df = pd.read_csv(file_path, sep=';', skiprows=4, names=['datetime'] + stations)
        df['datetime'] = pd.to_datetime(df['datetime'], format='%d.%m.%Y %H:%M', errors='coerce')
        for col in stations:
            df[col] = pd.to_numeric(df[col], errors='coerce')
        df.attrs['pollutant'] = pollutant
        df.attrs['unit'] = unit
        df.attrs['file_path'] = str(file_path)
        return df
    except Exception as e:
        logging.error(f"Error loading {file_path}: {e}")
        return pd.DataFrame()

def get_file_list(raw_data_dir: Path) -> List[Path]:
    """
    Get list of all CSV files in the air quality data directory.
    Args:
        raw_data_dir: Path to the raw data directory.
    Returns:
        Sorted list of CSV file Paths.
    """
    files = list(raw_data_dir.glob("ber_*.csv"))
    logging.info(f"Found {len(files)} CSV files")
    return sorted(files)

def create_master_dataset(files: List[Path]) -> pd.DataFrame:
    """
    Create a master dataset using the most consistent stations.
    If '117 Schildhornstraße' is present, use it; otherwise, use '010 Wedding'.
    Args:
        files: List of CSV file Paths.
    Returns:
        Master DataFrame with columns: datetime, value, pollutant, year, station.
    """
    master_data = []
    for file_path in files:
        df = load_csv_file(file_path)
        if df.empty:
            continue
        filename = file_path.name
        pollutant = filename.split('_')[1]
        year = filename.split('_')[2][:4]
        if '117 Schildhornstraße' in df.columns:
            station = '117 Schildhornstraße'
        elif '010 Wedding' in df.columns:
            station = '010 Wedding'
        else:
            logging.warning(f"Neither '117 Schildhornstraße' nor '010 Wedding' found in {filename}")
            continue
        station_data = df[['datetime', station]].copy()
        station_data.columns = ['datetime', 'value']
        station_data['pollutant'] = pollutant
        station_data['year'] = int(year)
        station_data['station'] = station
        station_data = station_data.dropna(subset=['value'])
        master_data.append(station_data)
    if master_data:
        master_df = pd.concat(master_data, ignore_index=True)
        master_df = master_df.sort_values(['pollutant', 'year', 'datetime'])
        logging.info(f"Master dataset created with {len(master_df)} records")
        return master_df
    else:
        logging.error("No data could be extracted")
        return pd.DataFrame()

def preprocess_data(master_df: pd.DataFrame) -> pd.DataFrame:
    """
    Preprocess the master dataset: remove negatives, outliers, and add features.
    Args:
        master_df: Raw master DataFrame.
    Returns:
        Preprocessed DataFrame with derived features.
    """
    df = master_df.copy()
    df = df[df['value'] >= 0]
    for pollutant in df['pollutant'].unique():
        pollutant_data = df[df['pollutant'] == pollutant]
        mean_val = pollutant_data['value'].mean()
        std_val = pollutant_data['value'].std()
        outlier_mask = (pollutant_data['value'] > mean_val + 5*std_val) | (pollutant_data['value'] < mean_val - 5*std_val)
        df = df[~((df['pollutant'] == pollutant) & outlier_mask)]
    df['month'] = df['datetime'].dt.month
    df['day_of_week'] = df['datetime'].dt.dayofweek
    df['hour'] = df['datetime'].dt.hour
    df['season'] = df['datetime'].dt.month.map({
        12: 'Winter', 1: 'Winter', 2: 'Winter',
        3: 'Spring', 4: 'Spring', 5: 'Spring',
        6: 'Summer', 7: 'Summer', 8: 'Summer',
        9: 'Autumn', 10: 'Autumn', 11: 'Autumn'
    })
    df['pandemic_period'] = df['year'].map({
        2018: 'Pre-pandemic',
        2021: 'During pandemic',
        2024: 'Post-pandemic'
    })
    return df
