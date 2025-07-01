import pandas as pd
import os

def load_yearly_data(year, folder_path):
    """Load all monthly traffic data files for a given year and combine them.
    
    This function loads Berlin traffic data from monthly CSV files, adds
    year and month columns, and combines them into a single DataFrame.
    
    Parameters
    ----------
    year : int
        The year to load data for (e.g., 2018, 2021, 2024)
    folder_path : str
        Path to the folder containing the CSV files
        
    Returns
    -------
    pandas.DataFrame
        Combined DataFrame with all months for the year, including
        'year' and 'month' columns
        
    Notes
    -----
    Expected file format: "det_val_hr_<year>_<MM>.csv"
    Files use semicolon (;) as field separator
    Missing files will generate warnings but processing continues
    """
    monthly_dataframes = []
    
    for month in range(1, 13):  # Months 1-12
        filename = f"det_val_hr_{year}_{month:02d}.csv"
        filepath = os.path.join(folder_path, filename)
        
        if os.path.exists(filepath):
            try:
                # Load the CSV with semicolon separator
                df_month = pd.read_csv(filepath, sep=';')
                
                # Add year and month columns
                df_month['year'] = year
                df_month['month'] = month
                
                monthly_dataframes.append(df_month)
                
                
            except Exception as e:
                print(f"Error loading {filename}: {e}")
        else:
            print(f"*** Warning: Missing file {filename} ***")
    
    if monthly_dataframes:
        # Combine all monthly DataFrames
        yearly_df = pd.concat(monthly_dataframes, ignore_index=True)
        print(f"Successfully combined {len(monthly_dataframes)} "
              f"months for year {year}")
        print(f"Total records: {len(yearly_df):,}")
        return yearly_df
    else:
        print(f"No data files found for year {year}")
        return pd.DataFrame()
    
import matplotlib.pyplot as plt

def plot_attribute_trend(attribute, dataframes, years):
    """
    Plots the trend of a given attribute across the 12 months of the year for different years.

    Parameters:
    - attribute (str): The column name of the attribute to plot (e.g., 'q_lkw_det_hr' for trucks).
    - dataframes (dict): A dictionary where keys are years and values are DataFrames for each year.
    - years (list): A list of years to include in the plot (e.g., [2018, 2021, 2024]).

    Returns:
    - None: Displays the plot.
    """

    for year in years:
        if year in dataframes and not dataframes[year].empty:
            df = dataframes[year]
            # Group by month and calculate the mean of the attribute
            monthly_trend = df.groupby('month')[attribute].mean()
            plt.plot(monthly_trend.index, monthly_trend.values, marker='o', label=f"{year}")
        else:
            print(f"Warning: No data available for {year}.")

    # Plot customization
    plt.title(f"Trend of {attribute} Across 12 Months", fontsize=14)
    plt.xlabel("Month", fontsize=12)
    plt.ylabel(f"{attribute} (Mean Value)", fontsize=12)
    plt.xticks(ticks=range(1, 13), labels=[
        "Jan", "Feb", "Mar", "Apr", "May", "Jun", 
        "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
    ])
    plt.legend(title="Year")
    plt.grid(alpha=0.3)
    plt.tight_layout()
