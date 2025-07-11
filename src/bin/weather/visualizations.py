"""
Visualization functions for weather data analysis.

This module contains functions to create and save plots as image files.
All plots are saved to the specified output directory.
"""

from data_anomaly_detection import rolling_anomaly_highlight
from pathlib import Path
import os
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import cycler

# Enable grid and update its appearance
plt.rcParams.update({'axes.grid': True})
plt.rcParams.update({'grid.color': 'silver'})
plt.rcParams.update({'grid.linestyle': '--'})

# Set figure resolution
plt.rcParams.update({'figure.dpi': 150})

# Hide the top and right spines
plt.rcParams.update({'axes.spines.top': False})
plt.rcParams.update({'axes.spines.right': False})

# Increase font sizes
plt.rcParams.update({'font.size': 12})  # General font size
plt.rcParams.update({'axes.titlesize': 14})  # Title font size
plt.rcParams.update({'axes.labelsize': 12})  # Axis label font size


# Import the rolling anomaly function


def setup_plot_style():
    """Set up consistent plot styling."""
    plt.style.use('default')
    sns.set_palette("husl")
    plt.rcParams['figure.dpi'] = 300
    plt.rcParams['savefig.dpi'] = 300
    plt.rcParams['savefig.bbox'] = 'tight'


def save_plot(fig, output_dir, filename, formats=['png']):
    """
    Save a matplotlib figure to specified formats.

    Parameters
    ----------
    fig : matplotlib.figure.Figure
        The figure to save
    output_dir : str
        Directory to save the plot
    filename : str
        Base filename (without extension)
    formats : list, optional
        List of formats to save (default: ['png'])
    """
    os.makedirs(output_dir, exist_ok=True)

    for fmt in formats:
        filepath = os.path.join(output_dir, f"{filename}.{fmt}")
        fig.savefig(filepath, format=fmt, bbox_inches='tight', dpi=300)

    plt.close(fig)
    print(f"✅ Saved plot: {filename}")


def plot_annual_air_analysis(df, years, output_dir):
    """
    Create annual air temperature and humidity analysis plots.

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned weather dataframe
    years : list
        Years to analyze
    output_dir : str
        Directory to save plots
    """
    setup_plot_style()

    # Create comparison plots
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 10))

    # Annual average temperature
    annual_temperature = df.groupby('year')['AIR_TEMPERATURE'].mean()
    colors = ['#1f77b4', '#ff7f0e', '#2ca02c']
    ax1.bar(annual_temperature.index,
            annual_temperature.values, color=colors, alpha=0.7)
    ax1.set_title('Annual Average Temperature', fontsize=14, fontweight='bold')
    ax1.set_xlabel('Year')
    ax1.set_ylabel('Temperature (°C)')
    ax1.grid(True, alpha=0.3)
    for i, v in enumerate(annual_temperature.values):
        ax1.text(annual_temperature.index[i], v + 0.1,
                 f'{v:.1f}°C', ha='center', fontweight='bold')

    # Annual average humidity
    annual_humidity = df.groupby('year')['RELATIVE_HUMIDITY'].mean()
    ax2.bar(annual_humidity.index, annual_humidity.values,
            color=colors, alpha=0.7)
    ax2.set_title('Annual Average Humidity', fontsize=14, fontweight='bold')
    ax2.set_xlabel('Year')
    ax2.set_ylabel('Relative Humidity (%)')
    ax2.grid(True, alpha=0.3)
    for i, v in enumerate(annual_humidity.values):
        ax2.text(annual_humidity.index[i], v + 0.5,
                 f'{v:.1f}%', ha='center', fontweight='bold')

    # Temperature distribution by year
    df.boxplot(column='AIR_TEMPERATURE', by='year', ax=ax3)
    ax3.set_title('Temperature Distribution by Year',
                  fontsize=14, fontweight='bold')
    ax3.set_xlabel('Year')
    ax3.set_ylabel('Temperature (°C)')
    ax3.grid(True, alpha=0.3)

    # Humidity distribution by year
    df.boxplot(column='RELATIVE_HUMIDITY', by='year', ax=ax4)
    ax4.set_title('Humidity Distribution by Year',
                  fontsize=14, fontweight='bold')
    ax4.set_xlabel('Year')
    ax4.set_ylabel('Relative Humidity (%)')
    ax4.grid(True, alpha=0.3)

    plt.tight_layout()
    save_plot(fig, output_dir, 'annual_air_temperature_humidity_analysis')


def plot_monthly_air_trends(df, monthly_temp, monthly_humidity, years, output_dir):
    """
    Create monthly air temperature and humidity trend plots.

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned weather dataframe
    monthly_temp : pd.DataFrame
        Monthly temperature pivot table
    monthly_humidity : pd.DataFrame
        Monthly humidity pivot table
    years : list
        Years to analyze
    output_dir : str
        Directory to save plots
    """
    setup_plot_style()

    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
              'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))

    # Monthly temperature trends
    colors = ['#1f77b4', '#ff7f0e', '#2ca02c']
    for i, year in enumerate(years):
        color = colors[i]
        label = f'{year} ({"Pre-COVID" if year == 2018 else "During COVID" if year == 2021 else "Post-COVID"})'
        ax1.plot(monthly_temp.index, monthly_temp[year], marker='o',
                 linewidth=2, color=color, label=label)

    ax1.set_title('Monthly Temperature Trends', fontsize=14, fontweight='bold')
    ax1.set_xlabel('Month')
    ax1.set_ylabel('Temperature (°C)')
    ax1.set_xticks(range(1, 13))
    ax1.set_xticklabels(months)
    ax1.legend()
    ax1.grid(True, alpha=0.3)

    # Monthly humidity trends
    for i, year in enumerate(years):
        color = colors[i]
        label = f'{year} ({"Pre-COVID" if year == 2018 else "During COVID" if year == 2021 else "Post-COVID"})'
        ax2.plot(monthly_humidity.index, monthly_humidity[year],
                 marker='o', linewidth=2, color=color, label=label)

    ax2.set_title('Monthly Humidity Trends', fontsize=14, fontweight='bold')
    ax2.set_xlabel('Month')
    ax2.set_ylabel('Relative Humidity (%)')
    ax2.set_xticks(range(1, 13))
    ax2.set_xticklabels(months)
    ax2.legend()
    ax2.grid(True, alpha=0.3)

    # Heatmap for temperature
    sns.heatmap(monthly_temp.T, annot=True, fmt='.1f', cmap='RdYlBu_r',
                ax=ax3, cbar_kws={'label': 'Temperature (°C)'})
    ax3.set_title('Temperature Heatmap by Month and Year',
                  fontsize=14, fontweight='bold')
    ax3.set_xlabel('Month')
    ax3.set_ylabel('Year')
    ax3.set_xticklabels(months)

    # Heatmap for humidity
    sns.heatmap(monthly_humidity.T, annot=True, fmt='.1f', cmap='Blues',
                ax=ax4, cbar_kws={'label': 'Humidity (%)'})
    ax4.set_title('Humidity Heatmap by Month and Year',
                  fontsize=14, fontweight='bold')
    ax4.set_xlabel('Month')
    ax4.set_ylabel('Year')
    ax4.set_xticklabels(months)

    plt.tight_layout()
    save_plot(fig, output_dir, 'monthly_air_temperature_humidity_trends')


def plot_air_anomaly_analysis(anomaly_results, df, years, output_dir):
    """
    Create air temperature and humidity anomaly analysis plots.

    Parameters
    ----------
    anomaly_results : dict
        Anomaly detection results
    df : pd.DataFrame
        Cleaned weather dataframe
    years : list
        Years to analyze
    output_dir : str
        Directory to save plots
    """
    setup_plot_style()

    columns = ['AIR_TEMPERATURE', 'RELATIVE_HUMIDITY']

    # First plot: Anomaly rates comparison
    fig, axs = plt.subplots(1, len(columns), figsize=(7*len(columns), 5))
    if len(columns) == 1:
        axs = [axs]

    colors = ['#1f77b4', '#ff7f0e', '#2ca02c']

    for i, col in enumerate(columns):
        rates = [anomaly_results[year][col]['anomalies'] /
                 anomaly_results[year][col]['total_records'] * 100 for year in years]
        axs[i].bar(years, rates, color=colors, alpha=0.7)
        axs[i].set_title(f'{col} Anomaly Rate by Year',
                         fontsize=14, fontweight='bold')
        axs[i].set_xlabel('Year')
        axs[i].set_ylabel('Anomaly Rate (%)')
        axs[i].grid(True, alpha=0.3)
        for j, v in enumerate(rates):
            axs[i].text(years[j], v + 0.01,
                        f'{v:.2f}%', ha='center', fontweight='bold')

    plt.tight_layout()
    save_plot(fig, output_dir, 'air_anomaly_rates_by_year')


def plot_2021_temperature_rolling_anomalies(df, output_dir):
    """
    Create 2021 temperature rolling anomaly plot with highlighted anomalies.

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned weather dataframe
    output_dir : str
        Directory to save plots
    """
    setup_plot_style()

    # Use the function to get 2021 data with anomalies
    data_2021 = rolling_anomaly_highlight(df, 'AIR_TEMPERATURE', 2021)

    # Create the plot
    fig, ax = plt.subplots(figsize=(12, 6))

    ax.plot(data_2021['datetime'], data_2021['AIR_TEMPERATURE'],
            alpha=0.6, color='blue', linewidth=0.5)
    ax.plot(data_2021['datetime'], data_2021['rolling_mean'],
            color='red', linewidth=2, label='7-day Rolling Mean')

    anomaly_points = data_2021[data_2021['anomaly'] == True]
    ax.scatter(anomaly_points['datetime'], anomaly_points['AIR_TEMPERATURE'],
               color='red', s=10, alpha=0.8, label=f'Anomalies ({len(anomaly_points)})')

    ax.set_title('2021 Temperature with Anomalies (During COVID)',
                 fontsize=14, fontweight='bold')
    ax.set_xlabel('Date')
    ax.set_ylabel('Temperature (°C)')
    ax.legend()

    ax.tick_params(axis='x', rotation=45)

    plt.tight_layout()
    save_plot(fig, output_dir, '2021_temperature_rolling_anomalies')


def plot_precipitation_analysis(df, monthly_precip, years, output_dir):
    """
    Create precipitation analysis plots.

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned weather dataframe
    monthly_precip : pd.DataFrame
        Monthly precipitation pivot table
    years : list
        Years to analyze
    output_dir : str
        Directory to save plots
    """
    setup_plot_style()

    annual_precip = df.groupby('year')['PRECIPITATION_HEIGHT'].mean()

    # Create comparison plots
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))

    colors = ['#1f77b4', '#ff7f0e', '#2ca02c']

    # Annual average precipitation
    ax1.bar(annual_precip.index, annual_precip.values, color=colors, alpha=0.7)
    ax1.set_title('Annual Average Precipitation',
                  fontsize=14, fontweight='bold')
    ax1.set_xlabel('Year')
    ax1.set_ylabel('Precipitation (mm)')
    ax1.grid(True, alpha=0.3)

    # Precipitation distribution (boxplot)
    df.boxplot(column='PRECIPITATION_HEIGHT', by='year', ax=ax2)
    ax2.set_title('Daily Precipitation Distribution',
                  fontsize=14, fontweight='bold')
    ax2.set_xlabel('Year')
    ax2.set_ylabel('Precipitation (mm)')
    ax2.grid(True, alpha=0.3)
    plt.suptitle('')

    plt.tight_layout()
    save_plot(fig, output_dir, 'annual_precipitation_analysis')

    # Monthly precipitation trends
    fig, ax = plt.subplots(figsize=(12, 6))

    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
              'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

    for i, year in enumerate(years):
        color = colors[i]
        label = f"{year} ({'Pre-COVID' if year == 2018 else 'During COVID' if year == 2021 else 'Post-COVID'})"
        ax.plot(range(
            1, 13), monthly_precip[year], marker='o', linewidth=2, color=color, label=label)

    ax.set_title('Monthly Precipitation Height Trends',
                 fontsize=14, fontweight='bold')
    ax.set_xlabel('Month')
    ax.set_ylabel('Precipitation Height (mm)')
    ax.set_xticks(range(1, 13))
    ax.set_xticklabels(months)
    ax.legend()
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    save_plot(fig, output_dir, 'monthly_precipitation_trends')


def plot_precipitation_anomalies(daily_precip, anomaly_results, years, output_dir):
    """
    Create precipitation anomaly analysis plots.

    Parameters
    ----------
    daily_precip : pd.DataFrame
        Daily precipitation data with anomalies
    anomaly_results : dict
        Anomaly detection results
    years : list
        Years to analyze
    output_dir : str
        Directory to save plots
    """
    setup_plot_style()

    # Calculate anomaly counts
    anomaly_counts = [anomaly_results[year]['anomalies'] for year in years]

    # Create clean visualization
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    fig.suptitle('Seasonal Anomaly Detection - Precipitation Analysis',
                 fontsize=14, fontweight='bold')

    # 1. Anomaly counts comparison
    ax1 = axes[0]
    periods = ['Pre-COVID\n(2018)', 'COVID\n(2021)', 'Post-COVID\n(2024)']
    colors = ['blue', 'red', 'green']

    bars = ax1.bar(periods, anomaly_counts, color=colors, alpha=0.7)
    ax1.set_ylabel('Number of Strong Anomalies')
    ax1.set_title('Strong Precipitation Anomalies by Period')
    ax1.grid(True, alpha=0.3)

    # 2. Time series with anomalies highlighted
    ax2 = axes[1]
    labels = ['Pre-COVID', 'COVID', 'Post-COVID']

    for year, color, label in zip(years, colors, labels):
        year_data = daily_precip[daily_precip['year']
                                 == year].sort_values('datetime')
        ax2.plot(year_data['datetime'], year_data['PRECIPITATION_HEIGHT'],
                 alpha=0.6, color=color, linewidth=1, label=label)

        # Highlight anomalies
        anomalies = year_data[year_data['strong_anomaly']]
        ax2.scatter(anomalies['datetime'], anomalies['PRECIPITATION_HEIGHT'],
                    color=color, s=20, marker='o', edgecolor='black', linewidth=0.5)

    ax2.set_ylabel('Daily Precipitation (mm)')
    ax2.set_title('Daily Precipitation with Anomalies Highlighted')
    ax2.legend()
    ax2.grid(True, alpha=0.3)

    plt.tight_layout()
    save_plot(fig, output_dir, 'precipitation_seasonal_anomaly_analysis')


def plot_wind_speed_analysis(df, monthly_wind_speed, wind_categories_pct, years, output_dir):
    """
    Create wind speed analysis plots.

    Parameters
    ----------
    df : pd.DataFrame
        Cleaned weather dataframe
    monthly_wind_speed : pd.DataFrame
        Monthly wind speed pivot table
    wind_categories_pct : pd.DataFrame
        Wind category percentage distribution
    years : list
        Years to analyze
    output_dir : str
        Directory to save plots
    """
    setup_plot_style()

    annual_wind_speed = df.groupby('year')['WIND_SPEED'].mean()

    # Create comparison plots
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))

    colors = ['#1f77b4', '#ff7f0e', '#2ca02c']

    # Annual average wind speed
    ax1.bar(annual_wind_speed.index,
            annual_wind_speed.values, color=colors, alpha=0.7)
    ax1.set_title('Annual Average Wind Speed', fontsize=14, fontweight='bold')
    ax1.set_xlabel('Year')
    ax1.set_ylabel('Wind Speed (m/s)')
    ax1.grid(True, alpha=0.3)

    # Wind speed distribution (boxplot)
    df.boxplot(column='WIND_SPEED', by='year', ax=ax2)
    ax2.set_title('Daily Wind Speed Distribution',
                  fontsize=14, fontweight='bold')
    ax2.set_xlabel('Year')
    ax2.set_ylabel('Wind Speed (m/s)')
    ax2.grid(True, alpha=0.3)
    plt.suptitle('')

    plt.tight_layout()
    save_plot(fig, output_dir, 'annual_wind_speed_analysis')

    # Wind category distribution
    categories = wind_categories_pct.columns.tolist()
    bar_width = 0.13
    x = np.arange(len(years))

    fig, ax = plt.subplots(figsize=(12, 6))

    for i, cat in enumerate(categories):
        ax.bar(x + i*bar_width,
               wind_categories_pct[cat], width=bar_width, label=cat)

    ax.set_xticks(x + bar_width*(len(categories)-1)/2)
    ax.set_xticklabels(years)
    ax.set_xlabel('Year')
    ax.set_ylabel('Percentage (%)')
    ax.set_title('Wind Speed Category Distribution by Year')
    ax.legend(title='Wind Category')
    ax.grid(axis='y', alpha=0.3)

    plt.tight_layout()
    save_plot(fig, output_dir, 'wind_speed_category_distribution')

    # Monthly wind speed trends
    fig, ax = plt.subplots(figsize=(12, 6))

    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
              'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

    for i, year in enumerate(years):
        color = colors[i]
        label = f"{year} ({'Pre-COVID' if year == 2018 else 'During COVID' if year == 2021 else 'Post-COVID'})"
        ax.plot(range(1, 13), monthly_wind_speed[year],
                marker='o', linewidth=2, color=color, label=label)

    ax.set_title('Monthly Wind Speed Trends', fontsize=14, fontweight='bold')
    ax.set_xlabel('Month')
    ax.set_ylabel('Wind Speed (m/s)')
    ax.set_xticks(range(1, 13))
    ax.set_xticklabels(months)
    ax.legend()
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    save_plot(fig, output_dir, 'monthly_wind_speed_trends')


def plot_wind_speed_anomalies(daily_wind_speed, anomaly_results, years, output_dir):
    """
    Create wind speed anomaly analysis plots.

    Parameters
    ----------
    daily_wind_speed : pd.DataFrame
        Daily wind speed data with anomalies
    anomaly_results : dict
        Anomaly detection results
    years : list
        Years to analyze
    output_dir : str
        Directory to save plots
    """
    setup_plot_style()

    # Calculate anomaly counts
    anomaly_counts = [anomaly_results[year]['anomalies'] for year in years]

    # Create clean visualization
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    fig.suptitle('Seasonal Anomaly Detection - Wind Speed Analysis',
                 fontsize=14, fontweight='bold')

    # 1. Anomaly counts comparison
    ax1 = axes[0]
    periods = ['Pre-COVID\n(2018)', 'COVID\n(2021)', 'Post-COVID\n(2024)']
    colors = ['blue', 'red', 'green']

    bars = ax1.bar(periods, anomaly_counts, color=colors, alpha=0.7)
    ax1.set_ylabel('Number of Strong Anomalies')
    ax1.set_title('Strong Wind Speed Anomalies by Period')
    ax1.grid(True, alpha=0.3)

    # 2. Time series with anomalies highlighted
    ax2 = axes[1]
    labels = ['Pre-COVID', 'COVID', 'Post-COVID']

    for year, color, label in zip(years, colors, labels):
        year_data = daily_wind_speed[daily_wind_speed['year'] == year].sort_values(
            'datetime')
        ax2.plot(year_data['datetime'], year_data['WIND_SPEED'],
                 alpha=0.6, color=color, linewidth=1, label=label)

        # Highlight anomalies
        anomalies = year_data[year_data['strong_anomaly']]
        ax2.scatter(anomalies['datetime'], anomalies['WIND_SPEED'],
                    color=color, s=20, marker='o', edgecolor='black', linewidth=0.5)

    ax2.set_ylabel('Daily Wind Speed (m/s)')
    ax2.set_title('Daily Wind Speed with Anomalies Highlighted')
    ax2.legend()
    ax2.grid(True, alpha=0.3)

    plt.tight_layout()
    save_plot(fig, output_dir, 'wind_speed_seasonal_anomaly_analysis')


def create_all_visualizations(analysis_results, df, output_dir, years=None):
    """
    Create all visualization plots for the weather analysis.

    Parameters
    ----------
    analysis_results : dict
        Complete analysis results from analysis_blocks
    df : pd.DataFrame
        Cleaned weather dataframe
    output_dir : str
        Directory to save all plots
    years : list, optional
        Years to analyze (default: [2018, 2021, 2024])
    """
    if years is None:
        years = [2018, 2021, 2024]

    print("🎨 Creating all visualizations...")

    # Air temperature and humidity plots
    air_results = analysis_results['air_temperature_humidity']
    plot_annual_air_analysis(df, years, output_dir)
    plot_monthly_air_trends(
        df, air_results['monthly_temp'], air_results['monthly_humidity'], years, output_dir)
    plot_air_anomaly_analysis(
        air_results['anomaly_results'], df, years, output_dir)

    # Add the 2021 temperature rolling anomaly plot
    plot_2021_temperature_rolling_anomalies(df, output_dir)

    # Precipitation plots
    precip_results = analysis_results['precipitation']
    plot_precipitation_analysis(
        df, precip_results['monthly_precip'], years, output_dir)
    plot_precipitation_anomalies(
        precip_results['daily_precip'], precip_results['anomaly_results'], years, output_dir)

    # Wind speed plots
    wind_results = analysis_results['wind_speed']
    plot_wind_speed_analysis(
        df, wind_results['monthly_wind_speed'], wind_results['wind_categories_pct'], years, output_dir)
    plot_wind_speed_anomalies(
        wind_results['daily_wind_speed'], wind_results['anomaly_results'], years, output_dir)

    print("✅ All visualizations created and saved!")
