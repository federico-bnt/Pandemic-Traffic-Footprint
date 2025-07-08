import numpy as np


def calculate_anomalies(data, threshold=2):
    mean_val = data.mean()
    std_val = data.std()
    z_scores = (data - mean_val) / std_val
    anomalies = np.abs(z_scores) > threshold
    return z_scores, anomalies, mean_val, std_val


def anomaly_detection_summary(df, columns, years=[2018, 2021, 2024], threshold=2):
    results = {}
    for year in years:
        year_data = df[df['year'] == year]
        results[year] = {}
        for col in columns:
            z, anom, mean, std = calculate_anomalies(year_data[col], threshold)
            results[year][col] = {
                'anomalies': anom.sum(),
                'mean': mean,
                'std': std,
                'total_records': len(year_data)
            }
    return results


def rolling_anomaly_highlight(df, value_col, year, window=168, threshold=2):
    data = df[df['year'] == year].copy().sort_values('datetime')
    data['rolling_mean'] = data[value_col].rolling(
        window=window, center=True).mean()
    data['rolling_std'] = data[value_col].rolling(
        window=window, center=True).std()
    data['anomaly'] = np.abs(
        data[value_col] - data['rolling_mean']) > (threshold * data['rolling_std'])
    return data


def seasonal_anomaly_detection(
    df,
    value_col='PRECIPITATION_HEIGHT',
    group_cols=['year', 'month', 'day'],
    baseline_year=2018,
    target_years=[2018, 2021, 2024],
    anomaly_threshold=2.0,
    min_std=0.5
):
    # Filter for target years
    df_target = df[df['year'].isin(target_years)].copy()

    # Aggregate to daily
    daily = df_target.groupby(group_cols).agg({
        value_col: 'sum',
        'datetime': 'first',
        'covid_period': 'first'
    }).reset_index()

    # Baseline: get monthly mean/std from baseline year
    baseline = daily[daily['year'] == baseline_year].copy()
    seasonal_baseline = baseline.groupby('month').agg({
        value_col: ['mean', 'std']
    }).round(3)
    seasonal_baseline.columns = ['monthly_mean', 'monthly_std']
    seasonal_baseline = seasonal_baseline.reset_index()

    # Merge baseline into daily data
    daily = daily.merge(seasonal_baseline, on='month')
    daily['adjusted_std'] = np.maximum(daily['monthly_std'], min_std)
    daily['seasonal_z_score'] = (
        daily[value_col] - daily['monthly_mean']
    ) / daily['adjusted_std']
    daily['strong_anomaly'] = np.abs(
        daily['seasonal_z_score']) > anomaly_threshold

    # Summary results per year
    results = {}
    for year in target_years:
        year_data = daily[daily['year'] == year]
        strong_count = year_data['strong_anomaly'].sum()
        total_days = len(year_data)
        percentage = strong_count / total_days * 100 if total_days > 0 else 0
        covid_period = year_data['covid_period'].iloc[0] if total_days > 0 else 'N/A'
        results[year] = {
            'period': covid_period,
            'anomalies': strong_count,
            'total_days': total_days,
            'percentage': percentage
        }
    return daily, results
