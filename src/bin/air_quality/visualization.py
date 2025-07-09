"""
visualization.py
Module for air quality EDA plots and figure generation.
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from pathlib import Path

def plot_pollutant_comparison(processed_df: pd.DataFrame, output_dir: Path) -> None:
    """
    Create box plots comparing pollutants across years and pandemic periods.
    Args:
        processed_df: Processed DataFrame
        output_dir: Output directory for saving plots
    """
    plt.figure(figsize=(16, 10))
    pollutants = processed_df['pollutant'].unique()
    n_pollutants = len(pollutants)
    cols = 3
    rows = (n_pollutants + cols - 1) // cols
    for i, pollutant in enumerate(pollutants, 1):
        plt.subplot(rows, cols, i)
        pollutant_data = processed_df[processed_df['pollutant'] == pollutant]
        sns.boxplot(data=pollutant_data, x='year', y='value', hue='pandemic_period')
        plt.title(f'{pollutant.upper()} Distribution by Year')
        plt.xlabel('Year')
        plt.ylabel(f'{pollutant.upper()} (µg/m³)')
        plt.xticks(rotation=45)
        plt.legend([], [], frameon=False)
    handles, labels = plt.gca().get_legend_handles_labels()
    plt.figlegend(handles, labels, loc='upper right', bbox_to_anchor=(0.98, 0.98))
    plt.tight_layout()
    plt.savefig(output_dir / "pollutant_comparison_boxplots.png", dpi=300, bbox_inches='tight')
    plt.close()

def plot_seasonal_patterns(processed_df: pd.DataFrame, output_dir: Path) -> None:
    """
    Create seasonal (monthly) pattern plots for each pollutant and year.
    Args:
        processed_df: Processed DataFrame
        output_dir: Output directory for saving plots
    """
    monthly_data = processed_df.groupby(['pollutant', 'year', 'month'])['value'].mean().reset_index()
    plt.figure(figsize=(16, 10))
    pollutants = processed_df['pollutant'].unique()
    n_pollutants = len(pollutants)
    cols = 3
    rows = (n_pollutants + cols - 1) // cols
    for i, pollutant in enumerate(pollutants, 1):
        plt.subplot(rows, cols, i)
        pollutant_data = monthly_data[monthly_data['pollutant'] == pollutant]
        for year in sorted(pollutant_data['year'].unique()):
            year_data = pollutant_data[pollutant_data['year'] == year]
            plt.plot(year_data['month'], year_data['value'], marker='o', label=f'{year}', linewidth=2)
        plt.title(f'{pollutant.upper()} Monthly Patterns')
        plt.xlabel('Month')
        plt.ylabel(f'{pollutant.upper()} (µg/m³)')
        plt.xticks(range(1, 13))
        plt.legend()
        plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(output_dir / "seasonal_patterns.png", dpi=300, bbox_inches='tight')
    plt.close()

def plot_hourly_patterns(processed_df: pd.DataFrame, output_dir: Path) -> None:
    """
    Create hourly pattern plots for each pollutant and year.
    Args:
        processed_df: Processed DataFrame
        output_dir: Output directory for saving plots
    """
    hourly_data = processed_df.groupby(['pollutant', 'year', 'hour'])['value'].mean().reset_index()
    plt.figure(figsize=(16, 10))
    pollutants = processed_df['pollutant'].unique()
    n_pollutants = len(pollutants)
    cols = 3
    rows = (n_pollutants + cols - 1) // cols
    for i, pollutant in enumerate(pollutants, 1):
        plt.subplot(rows, cols, i)
        pollutant_data = hourly_data[hourly_data['pollutant'] == pollutant]
        for year in sorted(pollutant_data['year'].unique()):
            year_data = pollutant_data[pollutant_data['year'] == year]
            plt.plot(year_data['hour'], year_data['value'], marker='o', label=f'{year}', linewidth=2)
        plt.title(f'{pollutant.upper()} Hourly Patterns')
        plt.xlabel('Hour of Day')
        plt.ylabel(f'{pollutant.upper()} (µg/m³)')
        plt.xticks(range(0, 24, 2))
        plt.legend()
        plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(output_dir / "hourly_patterns.png", dpi=300, bbox_inches='tight')
    plt.close()

def analyze_correlations(processed_df: pd.DataFrame, output_dir: Path) -> None:
    """
    Analyze correlations between pollutants and save heatmap and matrix.
    Args:
        processed_df: Processed DataFrame
        output_dir: Output directory for saving plots and CSV
    """
    daily_data = processed_df.groupby(['pollutant', processed_df['datetime'].dt.date])['value'].mean().reset_index()
    daily_data['datetime'] = pd.to_datetime(daily_data['datetime'])
    pivot_data = daily_data.pivot(index='datetime', columns='pollutant', values='value')
    correlation_matrix = pivot_data.corr()
    plt.figure(figsize=(12, 10))
    mask = np.triu(np.ones_like(correlation_matrix, dtype=bool))
    sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0, square=True, linewidths=0.5, cbar_kws={"shrink": .8})
    plt.title('Pollutant Correlation Matrix', fontsize=16)
    plt.tight_layout()
    plt.savefig(output_dir / "pollutant_correlations.png", dpi=300, bbox_inches='tight')
    plt.close()
    correlation_matrix.to_csv(output_dir / "correlation_matrix.csv")
