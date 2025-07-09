"""
analysis.py
Module for EDA, feature engineering, and statistical summaries for air quality data.
"""
import pandas as pd
from typing import Dict

def assess_data_quality(master_df: pd.DataFrame) -> Dict:
    """
    Assess the quality of the master dataset.
    Args:
        master_df: Master DataFrame
    Returns:
        Dictionary with quality metrics (missing, negative, outliers, stats by pollutant).
    """
    quality_metrics = {}
    quality_metrics['total_records'] = len(master_df)
    quality_metrics['missing_values'] = master_df['value'].isna().sum()
    quality_metrics['missing_percentage'] = (
        quality_metrics['missing_values'] / quality_metrics['total_records'] * 100
        if quality_metrics['total_records'] > 0 else 0
    )
    pollutant_stats = {}
    for pollutant in master_df['pollutant'].unique():
        pollutant_data = master_df[master_df['pollutant'] == pollutant]
        pollutant_stats[pollutant] = {
            'count': len(pollutant_data),
            'missing': pollutant_data['value'].isna().sum(),
            'min': pollutant_data['value'].min(),
            'max': pollutant_data['value'].max(),
            'mean': pollutant_data['value'].mean(),
            'std': pollutant_data['value'].std()
        }
    quality_metrics['pollutant_stats'] = pollutant_stats
    negative_values = (master_df['value'] < 0).sum()
    quality_metrics['negative_values'] = negative_values
    outliers = {}
    for pollutant in master_df['pollutant'].unique():
        pollutant_data = master_df[master_df['pollutant'] == pollutant]
        mean_val = pollutant_data['value'].mean()
        std_val = pollutant_data['value'].std()
        outlier_count = ((pollutant_data['value'] > mean_val + 3*std_val) |
                         (pollutant_data['value'] < mean_val - 3*std_val)).sum()
        outliers[pollutant] = outlier_count
    quality_metrics['outliers'] = outliers
    return quality_metrics

def create_summary_statistics(processed_df: pd.DataFrame) -> pd.DataFrame:
    """
    Create summary statistics for the processed dataset by pollutant, year, and pandemic period.
    Args:
        processed_df: Processed DataFrame
    Returns:
        Summary statistics DataFrame
    """
    summary_stats = processed_df.groupby(['pollutant', 'year', 'pandemic_period']).agg({
        'value': ['count', 'mean', 'std', 'min', 'max', 'median']
    }).round(2)
    summary_stats.columns = ['_'.join(col).strip() for col in summary_stats.columns]
    summary_stats = summary_stats.reset_index()
    return summary_stats

def generate_summary_report(processed_df: pd.DataFrame, quality_metrics: Dict, report_path) -> None:
    """
    Generate a comprehensive summary report as a markdown file.
    Args:
        processed_df: Processed DataFrame
        quality_metrics: Data quality metrics
        report_path: Path to save the markdown report
    """
    report_lines = []
    report_lines.append("# Air Quality Data Analysis Summary Report\n")
    report_lines.append("## Dataset Overview")
    report_lines.append(f"- Total records: {len(processed_df):,}")
    report_lines.append(f"- Date range: {processed_df['datetime'].min()} to {processed_df['datetime'].max()}")
    report_lines.append(f"- Pollutants: {', '.join(processed_df['pollutant'].unique())}")
    report_lines.append(f"- Years: {', '.join(map(str, sorted(processed_df['year'].unique())))}\n")
    report_lines.append("## Data Quality")
    report_lines.append(f"- Missing values: {quality_metrics['missing_values']:,} ({quality_metrics['missing_percentage']:.2f}%)")
    report_lines.append(f"- Negative values removed: {quality_metrics['negative_values']:,}\n")
    report_lines.append("## Station Selection")
    report_lines.append("- For each file, if '117 Schildhornstraße' is present, it was used; otherwise, '010 Wedding' was used.\n")
    report_lines.append("## Key Statistics by Pollutant")
    for pollutant in sorted(processed_df['pollutant'].unique()):
        pollutant_data = processed_df[processed_df['pollutant'] == pollutant]
        report_lines.append(f"\n### {pollutant.upper()}")
        report_lines.append(f"- Mean: {pollutant_data['value'].mean():.2f} µg/m³")
        report_lines.append(f"- Median: {pollutant_data['value'].median():.2f} µg/m³")
        report_lines.append(f"- Std Dev: {pollutant_data['value'].std():.2f} µg/m³")
        report_lines.append(f"- Range: {pollutant_data['value'].min():.2f} - {pollutant_data['value'].max():.2f} µg/m³")
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(report_lines))
