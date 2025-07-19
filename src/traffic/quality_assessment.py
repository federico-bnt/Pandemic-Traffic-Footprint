"""
Traffic data quality assessment script.

This script loads cleaned traffic data for specified years and
performs comprehensive quality checks, saving the results for further analysis.
"""
import argparse
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os
import sys

def assess_data_quality(df, year):
    """
    Perform comprehensive quality assessment on traffic data.
    
    Parameters
    ----------
    df : pandas.DataFrame
        Cleaned traffic data for a specific year
    year : int
        Year of the data
        
    Returns
    -------
    dict
        Dictionary containing quality metrics
    """
    quality_metrics = {
        'year': year,
        'total_records': len(df),
        'total_columns': len(df.columns)
    }
    
    # Check for missing values
    missing_values = df.isnull().sum()
    quality_metrics['missing_values_total'] = missing_values.sum()
    quality_metrics['missing_percentage'] = (missing_values.sum() / (len(df) * len(df.columns))) * 100
    
    # Data completeness by column
    for col in df.columns:
        quality_metrics[f'{col}_missing_count'] = missing_values[col]
        quality_metrics[f'{col}_completeness_pct'] = ((len(df) - missing_values[col]) / len(df)) * 100
    
    # Check for duplicates
    quality_metrics['duplicate_records'] = df.duplicated().sum()
    quality_metrics['duplicate_percentage'] = (df.duplicated().sum() / len(df)) * 100
    
    # Analyze numeric columns for outliers and data ranges
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    for col in numeric_cols:
        if col in df.columns and not df[col].empty:
            Q1 = df[col].quantile(0.25)
            Q3 = df[col].quantile(0.75)
            IQR = Q3 - Q1
            lower_bound = Q1 - 1.5 * IQR
            upper_bound = Q3 + 1.5 * IQR
            
            outliers = df[(df[col] < lower_bound) | (df[col] > upper_bound)]
            
            quality_metrics[f'{col}_min'] = df[col].min()
            quality_metrics[f'{col}_max'] = df[col].max()
            quality_metrics[f'{col}_mean'] = df[col].mean()
            quality_metrics[f'{col}_std'] = df[col].std()
            quality_metrics[f'{col}_outliers_count'] = len(outliers)
            quality_metrics[f'{col}_outliers_percentage'] = (len(outliers) / len(df)) * 100
    
    # Check temporal data consistency
    if 'year' in df.columns and 'month' in df.columns and 'hour' in df.columns:
        # Check for valid ranges
        invalid_months = df[(df['month'] < 1) | (df['month'] > 12)]
        invalid_hours = df[(df['hour'] < 0) | (df['hour'] > 23)]
        
        quality_metrics['invalid_months_count'] = len(invalid_months)
        quality_metrics['invalid_hours_count'] = len(invalid_hours)
        
        # Check temporal coverage
        unique_months = df['month'].nunique()
        unique_hours = df['hour'].nunique()
        
        quality_metrics['temporal_months_covered'] = unique_months
        quality_metrics['temporal_hours_covered'] = unique_hours
        quality_metrics['temporal_coverage_months_pct'] = (unique_months / 12) * 100
        quality_metrics['temporal_coverage_hours_pct'] = (unique_hours / 24) * 100
    
    return quality_metrics

def generate_quality_report(quality_metrics_list, output_dir):
    """
    Generate a comprehensive quality assessment report.
    
    Parameters
    ----------
    quality_metrics_list : list
        List of quality metrics dictionaries for each year
    output_dir : str
        Directory to save the report
    """
    # Create a DataFrame from quality metrics
    quality_df = pd.DataFrame(quality_metrics_list)
    
    # Save detailed metrics to CSV
    quality_df.to_csv(os.path.join(output_dir, "traffic_quality_assessment.csv"), index=False)
    
    # Generate summary report
    summary_lines = [
        "# Traffic Data Quality Assessment Report",
        f"Generated on: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "",
        "## Summary Statistics",
        ""
    ]
    
    for _, row in quality_df.iterrows():
        year = int(row['year'])
        summary_lines.extend([
            f"### Year {year}",
            f"- Total Records: {int(row['total_records']):,}",
            f"- Data Completeness: {row['missing_percentage']:.2f}% missing values",
            f"- Duplicate Records: {int(row['duplicate_records'])} ({row['duplicate_percentage']:.2f}%)",
            f"- Temporal Coverage: {row.get('temporal_months_covered', 'N/A')} months, {row.get('temporal_hours_covered', 'N/A')} hours",
            ""
        ])
    
    # Write summary report
    with open(os.path.join(output_dir, "traffic_quality_summary.md"), 'w') as f:
        f.write('\n'.join(summary_lines))

def create_quality_plots(quality_metrics_list, output_dir):
    """
    Create visualization plots for quality assessment.
    
    Parameters
    ----------
    quality_metrics_list : list
        List of quality metrics dictionaries for each year
    output_dir : str
        Directory to save the plots
    """
    quality_df = pd.DataFrame(quality_metrics_list)
    
    # Create plots
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    
    # Plot 1: Data completeness by year
    axes[0, 0].bar(quality_df['year'], 100 - quality_df['missing_percentage'])
    axes[0, 0].set_title('Data Completeness by Year')
    axes[0, 0].set_ylabel('Completeness (%)')
    axes[0, 0].set_xlabel('Year')
    axes[0, 0].set_ylim(0, 100)
    
    # Plot 2: Record counts by year
    axes[0, 1].bar(quality_df['year'], quality_df['total_records'])
    axes[0, 1].set_title('Total Records by Year')
    axes[0, 1].set_ylabel('Number of Records')
    axes[0, 1].set_xlabel('Year')
    
    # Plot 3: Duplicate percentage by year
    axes[1, 0].bar(quality_df['year'], quality_df['duplicate_percentage'])
    axes[1, 0].set_title('Duplicate Records by Year')
    axes[1, 0].set_ylabel('Duplicate Percentage (%)')
    axes[1, 0].set_xlabel('Year')
    
    # Plot 4: Temporal coverage
    if 'temporal_months_covered' in quality_df.columns:
        axes[1, 1].bar(quality_df['year'], quality_df['temporal_months_covered'])
        axes[1, 1].set_title('Temporal Coverage (Months) by Year')
        axes[1, 1].set_ylabel('Months Covered')
        axes[1, 1].set_xlabel('Year')
        axes[1, 1].set_ylim(0, 12)
    else:
        axes[1, 1].text(0.5, 0.5, 'Temporal data not available', 
                       ha='center', va='center', transform=axes[1, 1].transAxes)
        axes[1, 1].set_title('Temporal Coverage')
    
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "traffic_quality_plots.png"), dpi=300, bbox_inches='tight')
    plt.close()

def run_quality_assessment():
    """
    Assess quality of traffic data for specified years.

    Loads cleaned data files, performs comprehensive quality checks, 
    and saves the results including detailed metrics, summary report, and plots.
    """
    parser = argparse.ArgumentParser()
    parser.add_argument('--years', nargs='+', type=int, required=True)
    parser.add_argument('--data_folder', required=True, help="Folder containing cleaned traffic data")
    parser.add_argument('--output_folder', required=True, help="Folder to save quality assessment results")
    parser.add_argument('--plot_folder', required=False, default=None, help="Folder to save quality assessment plots")
    args = parser.parse_args()

    plot_output_folder = args.plot_folder if args.plot_folder else args.output_folder
    
    os.makedirs(args.output_folder, exist_ok=True)
    os.makedirs(plot_output_folder, exist_ok=True)
    quality_metrics_list = []
    
    for year in args.years:
        # Read cleaned data file
        input_file = os.path.join(args.data_folder, f"traffic_{year}_clean.csv")
        
        if not os.path.exists(input_file):
            print(f"Warning: Cleaned data file not found: {input_file}")
            continue
            
        try:
            df = pd.read_csv(input_file)
            print(f"Assessing quality for year {year}...")
            
            # Perform quality assessment
            quality_metrics = assess_data_quality(df, year)
            quality_metrics_list.append(quality_metrics)
            
            # Save individual year data copy for quality reference
            quality_df_copy = df.copy()
            quality_df_copy.to_csv(os.path.join(args.output_folder, f"traffic_{year}_quality_checked.csv"), index=False)
            
        except Exception as e:
            print(f"Error processing {input_file}: {e}")
            continue
    
    if quality_metrics_list:
        # Generate comprehensive quality report and plots
        generate_quality_report(quality_metrics_list, args.output_folder)
        create_quality_plots(quality_metrics_list, plot_output_folder)
        print(f"Quality assessment completed. Results saved to {args.output_folder}")
    else:
        print("No data files were successfully processed.")

if __name__ == "__main__":
    run_quality_assessment()
