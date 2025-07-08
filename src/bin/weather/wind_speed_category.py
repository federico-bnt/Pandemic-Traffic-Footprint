def categorize_wind_speed_ms(speed):
    if speed < 1.5:
        return 'Calm/Light air'
    elif speed < 3.3:
        return 'Light breeze'
    elif speed < 5.5:
        return 'Gentle breeze'
    elif speed < 8.0:
        return 'Moderate breeze'
    elif speed < 10.8:
        return 'Fresh breeze'
    else:
        return 'Strong breeze+'


def add_wind_category(df):
    df = df.copy()
    df['wind_category'] = df['WIND_SPEED'].apply(categorize_wind_speed_ms)
    return df


def wind_category_distribution(df):

    wind_cat_counts = df.groupby(
        ['year', 'wind_category']).size().unstack(fill_value=0)
    wind_cat_pct = wind_cat_counts.div(
        wind_cat_counts.sum(axis=1), axis=0) * 100
    return wind_cat_counts, wind_cat_pct


def wind_event_stats(df, threshold):

    events = df.groupby('year').apply(
        lambda x: (x['WIND_SPEED'] > threshold).sum())
    pct = df.groupby('year').apply(lambda x: (
        x['WIND_SPEED'] > threshold).mean() * 100)
    return events, pct
