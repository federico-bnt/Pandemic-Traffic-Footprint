"""
Master dataset creation and integration functions.

Combines air quality, traffic, and weather data into a unified dataset
for cross-domain analysis during the pandemic period.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import logging
from typing import List

def create_datetime_column(df: pd.DataFrame) -> pd.DataFrame:
    """Create datetime column from year/month/day/hour components if not exists."""
    df = df.copy()
    
    # If datetime already exists, return as is
    if 'datetime' in df.columns:
        df['datetime'] = pd.to_datetime(df['datetime'])
        return df
    
    # Create datetime from components (handle traffic data structure)
    required_cols = ['year', 'month', 'hour']
    if all(col in df.columns for col in required_cols):
        # Use day=1 if not available, or use existing 'day' column
        if 'day' not in df.columns:
            df['day'] = 1
        
        # Handle potential data type issues
        df['year'] = pd.to_numeric(df['year'], errors='coerce')
        df['month'] = pd.to_numeric(df['month'], errors='coerce')
        df['day'] = pd.to_numeric(df['day'], errors='coerce')
        df['hour'] = pd.to_numeric(df['hour'], errors='coerce')
        
        # Drop rows with invalid datetime components
        df = df.dropna(subset=['year', 'month', 'day', 'hour'])
        
        try:
            df['datetime'] = pd.to_datetime(df[['year', 'month', 'day', 'hour']])
        except Exception as e:
            logging.warning(f"Could not create datetime column: {e}")
            # Fallback: create a simple datetime 
            df['datetime'] = pd.to_datetime(f"{int(df['year'].iloc[0])}-01-01") if len(df) > 0 else pd.NaT
    
    return df

def prepare_air_quality_data(file_path: str) -> pd.DataFrame:
    """Load and prepare air quality data for integration."""
    logging.info(f"Loading air quality data from {file_path}")
    
    df = pd.read_csv(file_path)
    df = create_datetime_column(df)
    
    # Handle air quality data in long format (pollutant/value structure)
    if 'pollutant' in df.columns and 'value' in df.columns:
        logging.info("Air quality data in long format - pivoting pollutants to columns")
        
        # Focus on key pollutants based on correlation analysis
        # Avoid highly correlated pairs - choose PM2.5 over PM10, NO2 over NO
        key_pollutants = ['PM2.5', 'NO2', 'O3', 'PM10']  # Keep PM10 as backup
        
        # Filter to key pollutants if they exist
        available_pollutants = df['pollutant'].unique()
        focus_pollutants = [p for p in key_pollutants if p in available_pollutants]
        
        if focus_pollutants:
            df = df[df['pollutant'].isin(focus_pollutants)].copy()
            logging.info(f"Focusing on pollutants: {focus_pollutants}")
        
        # Pivot pollutants to separate columns
        pivot_df = df.pivot_table(
            index=['datetime', 'year', 'month', 'hour'] + (['station'] if 'station' in df.columns else []),
            columns='pollutant', 
            values='value',
            aggfunc='mean'
        ).reset_index()
        
        # Flatten column names
        pivot_df.columns.name = None
        
        # Rename pollutant columns with air_quality prefix
        pollutant_cols = [col for col in pivot_df.columns if col not in ['datetime', 'year', 'month', 'hour', 'station']]
        rename_dict = {col: f'air_quality_{col.replace(".", "_").replace(" ", "_")}' for col in pollutant_cols}
        pivot_df = pivot_df.rename(columns=rename_dict)
        
        # If multiple stations, aggregate by datetime
        if 'station' in pivot_df.columns:
            agg_cols = [col for col in pivot_df.columns if col.startswith('air_quality_')]
            agg_dict = {col: 'mean' for col in agg_cols}
            agg_dict.update({'year': 'first', 'month': 'first', 'hour': 'first'})
            pivot_df = pivot_df.groupby('datetime').agg(agg_dict).reset_index()
        
        return pivot_df
    else:
        # Data already in wide format
        logging.info("Air quality data already in wide format")
        group_cols = ['datetime', 'year', 'month', 'hour']
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        agg_cols = [col for col in numeric_cols if col not in group_cols]
        
        if agg_cols:
            agg_dict = {col: 'mean' for col in agg_cols}
            agg_dict.update({col: 'first' for col in group_cols if col in df.columns})
            df_agg = df.groupby('datetime').agg(agg_dict).reset_index()
            
            # Add air_quality prefix to value columns
            rename_dict = {col: f'air_quality_{col}' for col in agg_cols}
            df_agg = df_agg.rename(columns=rename_dict)
            return df_agg
    
    return df

def prepare_traffic_data(file_paths: List[str]) -> pd.DataFrame:
    """Load and prepare traffic data for integration."""
    logging.info(f"Loading traffic data from {len(file_paths)} files")
    
    traffic_dfs = []
    
    for path in file_paths:
        logging.info(f"Processing traffic file: {path}")
        df = pd.read_csv(path)
        
        # Create datetime column from components
        df = create_datetime_column(df)
        
        # Add year info if missing
        if 'year' not in df.columns:
            # Try to extract year from filename
            import re
            year_match = re.search(r'(2018|2021|2024)', path)
            if year_match:
                df['year'] = int(year_match.group(1))
        
        traffic_dfs.append(df)
    
    # Combine all traffic data
    combined_df = pd.concat(traffic_dfs, ignore_index=True)
    logging.info(f"Combined traffic data shape: {combined_df.shape}")
    
    # Define key traffic metrics to focus on
    traffic_metrics = [
        'q_kfz_det_hr',  # Total vehicle count per hour
        'v_kfz_det_hr',  # Average speed of all vehicles
        'q_pkw_det_hr',  # Car count per hour  
        'v_pkw_det_hr',  # Average car speed
        'q_lkw_det_hr',  # Truck count per hour
        'v_lkw_det_hr'   # Average truck speed
    ]
    
    # Keep only existing metrics
    existing_metrics = [col for col in traffic_metrics if col in combined_df.columns]
    logging.info(f"Available traffic metrics: {existing_metrics}")
    
    if existing_metrics and 'datetime' in combined_df.columns:
        # Aggregate by datetime (hourly level)
        agg_dict = {col: 'mean' for col in existing_metrics}
        agg_dict.update({'year': 'first', 'month': 'first', 'hour': 'first'})
        
        # Group by datetime and aggregate
        traffic_agg = combined_df.groupby('datetime').agg(agg_dict).reset_index()
        
        # Rename with traffic prefix and clean names
        rename_dict = {}
        for col in existing_metrics:
            clean_name = col.replace('_det_hr', '').replace('_', '_')
            rename_dict[col] = f'traffic_{clean_name}'
        
        traffic_agg = traffic_agg.rename(columns=rename_dict)
        
        logging.info(f"Aggregated traffic data shape: {traffic_agg.shape}")
        return traffic_agg
    
    return combined_df

def prepare_weather_data(file_path: str) -> pd.DataFrame:
    """Load and prepare weather data for integration."""
    logging.info(f"Loading weather data from {file_path}")
    
    df = pd.read_csv(file_path)
    
    # Handle weather data structure - check for existing datetime columns
    if 'datetime' not in df.columns:
        # Check for common weather datetime column names
        datetime_candidates = ['MEASUREMENT_DATE', 'MESS_DATUM', 'date', 'Date', 'DATE']
        datetime_col = None
        
        for candidate in datetime_candidates:
            if candidate in df.columns:
                datetime_col = candidate
                break
        
        if datetime_col:
            logging.info(f"Found datetime column: {datetime_col}")
            try:
                # Handle MEASUREMENT_DATE format (YYYYMMDDHH)
                if datetime_col == 'MEASUREMENT_DATE':
                    df['datetime'] = pd.to_datetime(df[datetime_col], format='%Y%m%d%H')
                    logging.info(f"Successfully converted {datetime_col} with format %Y%m%d%H")
                else:
                    df['datetime'] = pd.to_datetime(df[datetime_col])
                    logging.info(f"Successfully converted {datetime_col} to datetime")
            except Exception as e:
                logging.warning(f"Could not convert {datetime_col} to datetime: {e}")
                # Fallback to component creation
                df = create_datetime_column(df)
        else:
            # Try to create from components
            df = create_datetime_column(df)
    
    # Identify numeric weather columns (exclude temporal and ID columns)
    exclude_cols = [
        'datetime', 'year', 'month', 'day', 'hour', 'covid_period', 'pandemic_period',
        'MESS_DATUM_WS_ID', 'MESS_DATUM', 'STATIONS_ID', 'QN', 'eor',
        'MEASUREMENT_DATE'  # Add the original date column to exclusions
    ]
    
    # Get numeric columns
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    weather_cols = [col for col in numeric_cols if col not in exclude_cols]
    
    # Focus on key weather parameters (common meteorological variables)
    key_weather_vars = [
        'TT_TU',    # Air temperature 
        'RF_TU',    # Relative humidity
        'P_TU',     # Pressure
        'FF_TU',    # Wind speed
        'DD_TU',    # Wind direction  
        'PP_TU',    # Precipitation
        'VV_TU',    # Visibility
        'TD_TU',    # Dew point
        # Also handle the actual column names we see in the data
        'AIR_TEMPERATURE',
        'RELATIVE_HUMIDITY', 
        'PRECIPITATION_HEIGHT',
        'WIND_SPEED',
        'WIND_DIRECTION'
    ]
    
    # Keep key variables that exist in the data
    focus_weather = [col for col in key_weather_vars if col in weather_cols]
    if not focus_weather:
        # If key variables not found, use all available numeric weather columns
        focus_weather = weather_cols[:8]  # Limit to first 8 to avoid too many variables
    
    logging.info(f"Available weather variables: {focus_weather}")
    
    if focus_weather and 'datetime' in df.columns:
        # Extract temporal components if not present
        if 'year' not in df.columns:
            df['year'] = df['datetime'].dt.year
        if 'month' not in df.columns:
            df['month'] = df['datetime'].dt.month
        if 'hour' not in df.columns:
            df['hour'] = df['datetime'].dt.hour
            
        # Aggregate by datetime (hourly level)
        agg_dict = {col: 'mean' for col in focus_weather}
        agg_dict.update({'year': 'first', 'month': 'first', 'hour': 'first'})
        
        # Group by datetime and aggregate
        weather_agg = df.groupby('datetime').agg(agg_dict).reset_index()
        
        # Rename with weather prefix and clean names
        rename_dict = {col: f'weather_{col}' for col in focus_weather}
        weather_agg = weather_agg.rename(columns=rename_dict)
        
        logging.info(f"Aggregated weather data shape: {weather_agg.shape}")
        logging.info(f"Weather data columns: {list(weather_agg.columns)}")
        return weather_agg
    else:
        logging.error(f"No datetime column found in weather data. Available columns: {list(df.columns)}")
        return df

def create_master_dataset(air_quality_path: str, traffic_paths: List[str], 
                         weather_path: str, output_path: str) -> pd.DataFrame:
    """Create integrated master dataset from all three data sources."""
    
    logging.info("Creating master integrated dataset...")
    
    # Load and prepare each dataset
    air_df = prepare_air_quality_data(air_quality_path)
    traffic_df = prepare_traffic_data(traffic_paths)
    weather_df = prepare_weather_data(weather_path)
    
    logging.info(f"Air quality shape: {air_df.shape}")
    logging.info(f"Traffic shape: {traffic_df.shape}")
    logging.info(f"Weather shape: {weather_df.shape}")
    
    # Start with the dataset that has the most complete datetime coverage
    # Usually air quality has good temporal coverage
    master_df = air_df.copy()
    
    # Left join traffic data (keep all air quality records)
    master_df = pd.merge(master_df, traffic_df, on='datetime', how='left', suffixes=('', '_traffic'))
    
    # Left join weather data
    master_df = pd.merge(master_df, weather_df, on='datetime', how='left', suffixes=('', '_weather'))
    
    # Clean duplicate columns from suffixes
    cols_to_drop = [col for col in master_df.columns if col.endswith('_traffic') or col.endswith('_weather')]
    for col in cols_to_drop:
        base_col = col.replace('_traffic', '').replace('_weather', '')
        if base_col in master_df.columns:
            master_df.drop(columns=[col], inplace=True)
    
    # Add consistent pandemic period labels
    master_df['pandemic_period'] = master_df['year'].map({
        2018: 'Pre-pandemic',
        2021: 'During pandemic',
        2024: 'Post-pandemic'
    })
    
    # Sort by datetime
    master_df = master_df.sort_values('datetime').reset_index(drop=True)
    
    # Save the master dataset
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    master_df.to_csv(output_path, index=False)
    
    logging.info(f"Master dataset created with shape: {master_df.shape}")
    logging.info(f"Saved to: {output_path}")
    
    return master_df

def create_correlation_analysis(master_df: pd.DataFrame, plot_output: str, 
                              summary_output: str) -> None:
    """Create comprehensive cross-domain correlation analysis with scatter plots."""
    
    logging.info("Creating enhanced correlation analysis...")
    
    # Select numeric columns for analysis
    numeric_cols = master_df.select_dtypes(include=[np.number]).columns.tolist()
    exclude_cols = ['year', 'month', 'hour', 'day']
    analysis_cols = [col for col in numeric_cols if col not in exclude_cols]
    
    if len(analysis_cols) < 2:
        logging.warning("Not enough numeric columns for correlation analysis")
        return
    
    # Remove columns with too many NaN values (>70%) or constant values
    valid_cols = []
    for col in analysis_cols:
        series = master_df[col]
        if (series.notna().sum() / len(master_df) > 0.3 and  # At least 30% valid data
            series.nunique() > 1):  # Not constant
            valid_cols.append(col)
    
    if len(valid_cols) < 2:
        logging.warning("Not enough valid columns after filtering")
        return
    
    # Categorize variables by domain
    air_vars = [col for col in valid_cols if col.startswith('air_quality_')]
    traffic_vars = [col for col in valid_cols if col.startswith('traffic_')]
    weather_vars = [col for col in valid_cols if col.startswith('weather_')]
    
    logging.info(f"Analyzing {len(valid_cols)} variables across domains:")
    logging.info(f"  Air Quality: {len(air_vars)} variables")
    logging.info(f"  Traffic: {len(traffic_vars)} variables") 
    logging.info(f"  Weather: {len(weather_vars)} variables")
    
    # Calculate correlation matrix
    corr_data = master_df[valid_cols].copy()
    correlation_matrix = corr_data.corr()
    
    # Create visualization with 2x3 layout for better cross-domain analysis
    fig, axes = plt.subplots(2, 3, figsize=(24, 16))
    fig.suptitle('Pandemic Traffic Footprint - Cross-Domain Correlation Analysis', 
                 fontsize=18, fontweight='bold')
    
    # 1. Full correlation heatmap (no text annotations for cleaner look)
    sns.heatmap(correlation_matrix, annot=False, cmap='RdBu_r', center=0,
                square=True, ax=axes[0,0], cbar_kws={'label': 'Correlation'},
                xticklabels=[col.replace('_', ' ').replace('air quality', 'AQ').replace('traffic', 'TR').replace('weather', 'WX') for col in correlation_matrix.columns],
                yticklabels=[col.replace('_', ' ').replace('air quality', 'AQ').replace('traffic', 'TR').replace('weather', 'WX') for col in correlation_matrix.columns])
    axes[0,0].set_title('Complete Cross-Domain Correlation Matrix')
    axes[0,0].tick_params(axis='x', rotation=45, labelsize=8)
    axes[0,0].tick_params(axis='y', rotation=0, labelsize=8)
    
    # 2. Cross-domain correlation focus
    # Create cross-domain correlation submatrix
    cross_domain_correlations = []
    
    # Air Quality vs Traffic
    if air_vars and traffic_vars:
        for air_var in air_vars:
            for traffic_var in traffic_vars:
                corr_val = correlation_matrix.loc[air_var, traffic_var]
                cross_domain_correlations.append(('Air-Traffic', f"{air_var.split('_')[-1]} vs {traffic_var.split('_')[-1]}", corr_val))
    
    # Air Quality vs Weather  
    if air_vars and weather_vars:
        for air_var in air_vars:
            for weather_var in weather_vars:
                corr_val = correlation_matrix.loc[air_var, weather_var]
                cross_domain_correlations.append(('Air-Weather', f"{air_var.split('_')[-1]} vs {weather_var.split('_')[-1]}", corr_val))
    
    # Traffic vs Weather
    if traffic_vars and weather_vars:
        for traffic_var in traffic_vars:
            for weather_var in weather_vars:
                corr_val = correlation_matrix.loc[traffic_var, weather_var]
                cross_domain_correlations.append(('Traffic-Weather', f"{traffic_var.split('_')[-1]} vs {weather_var.split('_')[-1]}", corr_val))
    
    # Plot top cross-domain correlations
    if cross_domain_correlations:
        # Sort by absolute correlation value
        cross_domain_correlations.sort(key=lambda x: abs(x[2]), reverse=True)
        top_15 = cross_domain_correlations[:15]
        
        pair_labels = [f"{item[1]}" for item in top_15]
        corr_values = [item[2] for item in top_15]
        domain_types = [item[0] for item in top_15]
        
        # Color by domain pair type
        colors = ['#ff7f0e' if dt == 'Air-Traffic' else '#2ca02c' if dt == 'Air-Weather' else '#1f77b4' for dt in domain_types]
        
        bars = axes[0,1].barh(range(len(corr_values)), corr_values, color=colors)
        axes[0,1].set_yticks(range(len(corr_values)))
        axes[0,1].set_yticklabels(pair_labels, fontsize=9)
        axes[0,1].set_xlabel('Correlation Coefficient')
        axes[0,1].set_title('Top 15 Cross-Domain Correlations')
        axes[0,1].grid(axis='x', alpha=0.3)
        axes[0,1].axvline(x=0, color='black', linestyle='-', alpha=0.3)
        
        # Add legend
        from matplotlib.patches import Patch
        legend_elements = [Patch(facecolor='#ff7f0e', label='Air Quality ↔ Traffic'),
                          Patch(facecolor='#2ca02c', label='Air Quality ↔ Weather'),
                          Patch(facecolor='#1f77b4', label='Traffic ↔ Weather')]
        axes[0,1].legend(handles=legend_elements, loc='lower right')
    
    # 3. Scatter plot: Strongest Air Quality vs Traffic correlation
    if air_vars and traffic_vars and cross_domain_correlations:
        # Find strongest air-traffic correlation
        air_traffic_corrs = [(item[1], item[2]) for item in cross_domain_correlations if item[0] == 'Air-Traffic']
        if air_traffic_corrs:
            strongest_at = max(air_traffic_corrs, key=lambda x: abs(x[1]))
            # Extract variable names
            var_names = strongest_at[0].split(' vs ')
            air_var = next((col for col in air_vars if col.endswith(var_names[0])), air_vars[0])
            traffic_var = next((col for col in traffic_vars if col.endswith(var_names[1])), traffic_vars[0])
            
            # Create scatter plot with pandemic period coloring
            if 'pandemic_period' in master_df.columns:
                periods = master_df['pandemic_period'].unique()
                colors = ['#1f77b4', '#ff7f0e', '#2ca02c']
                for i, period in enumerate(periods):
                    if pd.notna(period):
                        period_data = master_df[master_df['pandemic_period'] == period]
                        valid_data = period_data[[air_var, traffic_var]].dropna()
                        if len(valid_data) > 0:
                            axes[0,2].scatter(valid_data[air_var], valid_data[traffic_var], 
                                            alpha=0.6, label=period, s=15, c=colors[i % len(colors)])
                
                axes[0,2].set_xlabel(air_var.replace('_', ' ').title())
                axes[0,2].set_ylabel(traffic_var.replace('_', ' ').title())
                axes[0,2].set_title(f'Air Quality vs Traffic\n{strongest_at[0]} (r={strongest_at[1]:.3f})')
                axes[0,2].legend()
                axes[0,2].grid(alpha=0.3)
    
    # 4. Scatter plot: Strongest Air Quality vs Weather correlation  
    if air_vars and weather_vars:
        # Find strongest air-weather correlation
        air_weather_corrs = [(item[1], item[2]) for item in cross_domain_correlations if item[0] == 'Air-Weather']
        if air_weather_corrs:
            strongest_aw = max(air_weather_corrs, key=lambda x: abs(x[1]))
            # Extract variable names
            var_names = strongest_aw[0].split(' vs ')
            air_var = next((col for col in air_vars if col.endswith(var_names[0])), air_vars[0])
            weather_var = next((col for col in weather_vars if col.endswith(var_names[1])), weather_vars[0])
            
            # Create scatter plot with pandemic period coloring
            if 'pandemic_period' in master_df.columns:
                periods = master_df['pandemic_period'].unique()
                colors = ['#1f77b4', '#ff7f0e', '#2ca02c']
                for i, period in enumerate(periods):
                    if pd.notna(period):
                        period_data = master_df[master_df['pandemic_period'] == period]
                        valid_data = period_data[[air_var, weather_var]].dropna()
                        if len(valid_data) > 0:
                            axes[1,0].scatter(valid_data[air_var], valid_data[weather_var], 
                                            alpha=0.6, label=period, s=15, c=colors[i % len(colors)])
                
                axes[1,0].set_xlabel(air_var.replace('_', ' ').title())
                axes[1,0].set_ylabel(weather_var.replace('_', ' ').title())
                axes[1,0].set_title(f'Air Quality vs Weather\n{strongest_aw[0]} (r={strongest_aw[1]:.3f})')
                axes[1,0].legend()
                axes[1,0].grid(alpha=0.3)
    
    # 5. Scatter plot: Strongest Traffic vs Weather correlation
    if traffic_vars and weather_vars:
        # Find strongest traffic-weather correlation
        traffic_weather_corrs = [(item[1], item[2]) for item in cross_domain_correlations if item[0] == 'Traffic-Weather']
        if traffic_weather_corrs:
            strongest_tw = max(traffic_weather_corrs, key=lambda x: abs(x[1]))
            # Extract variable names
            var_names = strongest_tw[0].split(' vs ')
            traffic_var = next((col for col in traffic_vars if col.endswith(var_names[0])), traffic_vars[0])
            weather_var = next((col for col in weather_vars if col.endswith(var_names[1])), weather_vars[0])
            
            # Create scatter plot with pandemic period coloring
            if 'pandemic_period' in master_df.columns:
                periods = master_df['pandemic_period'].unique()
                colors = ['#1f77b4', '#ff7f0e', '#2ca02c']
                for i, period in enumerate(periods):
                    if pd.notna(period):
                        period_data = master_df[master_df['pandemic_period'] == period]
                        valid_data = period_data[[traffic_var, weather_var]].dropna()
                        if len(valid_data) > 0:
                            axes[1,1].scatter(valid_data[traffic_var], valid_data[weather_var], 
                                            alpha=0.6, label=period, s=15, c=colors[i % len(colors)])
                
                axes[1,1].set_xlabel(traffic_var.replace('_', ' ').title())
                axes[1,1].set_ylabel(weather_var.replace('_', ' ').title())
                axes[1,1].set_title(f'Traffic vs Weather\n{strongest_tw[0]} (r={strongest_tw[1]:.3f})')
                axes[1,1].legend()
                axes[1,1].grid(alpha=0.3)
    
    # 6. Pandemic period comparison
    if 'pandemic_period' in master_df.columns:
        period_corr_strength = {}
        period_data_counts = {}
        
        for period in master_df['pandemic_period'].unique():
            if pd.notna(period):
                period_data = master_df[master_df['pandemic_period'] == period]
                if len(period_data) > 10:  # Enough data for meaningful correlation
                    period_corr = period_data[valid_cols].corr()
                    # Calculate mean absolute correlation (excluding diagonal)
                    mask = ~np.eye(period_corr.shape[0], dtype=bool)
                    period_corr_strength[period] = period_corr.abs().values[mask].mean()
                    period_data_counts[period] = len(period_data)
        
        if period_corr_strength:
            periods = list(period_corr_strength.keys())
            strengths = list(period_corr_strength.values())
            colors = ['#1f77b4', '#ff7f0e', '#2ca02c']
            
            bars = axes[1,2].bar(periods, strengths, color=colors[:len(periods)])
            axes[1,2].set_ylabel('Mean Absolute Correlation')
            axes[1,2].set_title('Average Correlation Strength by Period')
            axes[1,2].tick_params(axis='x', rotation=45)
            
            # Add data count annotations
            for i, (period, count) in enumerate(period_data_counts.items()):
                axes[1,2].text(i, strengths[i] + 0.01, f'n={count}', 
                              ha='center', va='bottom', fontsize=9)
    
    plt.tight_layout()
    
    # Save plot
    Path(plot_output).parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(plot_output, dpi=300, bbox_inches='tight')
    plt.close()
    
    # Create comprehensive summary statistics
    summary_data = {
        'total_records': len(master_df),
        'date_range_start': str(master_df['datetime'].min()) if 'datetime' in master_df.columns else 'Unknown',
        'date_range_end': str(master_df['datetime'].max()) if 'datetime' in master_df.columns else 'Unknown',
        'total_variables_analyzed': len(valid_cols),
        'air_quality_vars': len(air_vars),
        'traffic_vars': len(traffic_vars),
        'weather_vars': len(weather_vars),
        'mean_correlation_strength': correlation_matrix.abs().mean().mean(),
        'max_correlation': correlation_matrix.abs().max().max(),
        'cross_domain_correlations_count': len(cross_domain_correlations),
        'strongest_cross_domain_correlation': cross_domain_correlations[0][2] if cross_domain_correlations else 0,
        'strongest_pair': cross_domain_correlations[0][1] if cross_domain_correlations else 'None'
    }
    
    # Add pandemic period breakdowns
    if 'pandemic_period' in master_df.columns:
        for period in master_df['pandemic_period'].unique():
            if pd.notna(period):
                count = len(master_df[master_df['pandemic_period'] == period])
                clean_period = period.lower().replace(" ", "_").replace("-", "_")
                summary_data[f'{clean_period}_records'] = count
                
                # Add period-specific correlation strength
                if period in period_corr_strength:
                    summary_data[f'{clean_period}_avg_correlation'] = period_corr_strength[period]
    
    # Add data completeness info
    for col in valid_cols:
        completeness = master_df[col].notna().sum() / len(master_df)
        domain = col.split('_')[0] if '_' in col else 'other'
        var_name = '_'.join(col.split('_')[1:]) if '_' in col else col
        summary_data[f'{domain}_{var_name}_completeness'] = completeness
    
    # Save summary
    summary_df = pd.DataFrame([summary_data])
    Path(summary_output).parent.mkdir(parents=True, exist_ok=True)
    summary_df.to_csv(summary_output, index=False)
    
    logging.info(f"Enhanced correlation analysis saved to: {plot_output}")
    logging.info(f"Summary statistics saved to: {summary_output}")
    logging.info(f"Analyzed {len(valid_cols)} variables across {len(master_df)} records")
    logging.info(f"Found {len(cross_domain_correlations)} cross-domain correlations")
    logging.info(f"Air Quality: {len(air_vars)}, Traffic: {len(traffic_vars)}, Weather: {len(weather_vars)} variables")
