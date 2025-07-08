"""
Utility functions for preprocessing and merging weather CSV data.

Includes:
- Filtering and cleaning weather data for selected years.
- Merging multiple CSVs on a common column.
"""

import os
import pandas as pd


def preprocess_weather_data(
    input_path,
    output_path,
    selected_years=('2018', '2021', '2024'),
    column_mapping=None,
    date_column="MESS_DATUM"
):
    """
    Load and clean weather data: filters selected years, removes constant columns,  optionally renames columns, and saves to CSV.

    Parameters
    ----------
    input_path : str
        Path to the input CSV file.
    output_path : str
        Path to save the cleaned CSV file.
    selected_years : tuple of str, optional
        Years to keep (default: '2018', '2021', '2024').
    column_mapping : dict, optional
        Optional mapping for renaming columns.
    date_column : str, optional
        Column used to extract year info (default: 'MESS_DATUM').

    Returns
    -------
    None
        The function saves the preprocessed CSV file to the specified output path.

    """
    try:
        df = pd.read_csv(input_path, sep=';', skipinitialspace=True)
    except FileNotFoundError as exc:
        raise FileNotFoundError(f"Input file not found: {input_path}") from exc
    except pd.errors.ParserError as exc:
        raise ValueError(f"Failed to parse CSV file: {input_path}") from exc

    if date_column not in df.columns:
        raise KeyError(f"Date column '{date_column}' not found in data.")

    df.columns = df.columns.str.strip()
    df[date_column] = df[date_column].astype(str)
    df['YEAR'] = df[date_column].str[:4]

    df = df[df['YEAR'].isin(selected_years)]
    df.drop(columns=['YEAR'], inplace=True)
    df = df.loc[:, df.nunique() > 1]

    if column_mapping:
        missing_cols = set(column_mapping.keys()) - set(df.columns)
        if missing_cols:
            raise KeyError(f"Columns to rename not found: {missing_cols}")
        df.rename(columns=column_mapping, inplace=True)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"✅ Saved: {output_path}")


def merge_csvs_on_column(file_paths, on_column, how='inner'):
    """
    Merge multiple CSV files on a common column.

    Parameters
    ----------
    file_paths : list of str
        List of CSV file paths (at least 2).
    on_column : str
        Column name to join on.
    how : str, optional
        Merge method ('inner', 'outer', etc.), default is 'inner'.

    Returns
    -------
    pd.DataFrame
        Merged DataFrame.
    """
    if not file_paths or len(file_paths) < 2:
        raise ValueError("At least two CSV file paths must be provided.")

    try:
        merged_df = pd.read_csv(file_paths[0])
    except FileNotFoundError as exc:
        raise FileNotFoundError(f"File not found: {file_paths[0]}") from exc
    except Exception as exc:
        raise RuntimeError(f"Error reading file {file_paths[0]}") from exc

    for file_path in file_paths[1:]:
        try:
            df = pd.read_csv(file_path)
        except FileNotFoundError as exc:
            raise FileNotFoundError(f"File not found: {file_path}") from exc
        except Exception as exc:
            raise RuntimeError(f"Error reading file {file_path}") from exc

        if on_column not in df.columns or on_column not in merged_df.columns:
            raise KeyError(
                f"Merge column '{on_column}' missing in one of the files.")

        merged_df = pd.merge(merged_df, df, on=on_column, how=how)

    return merged_df
