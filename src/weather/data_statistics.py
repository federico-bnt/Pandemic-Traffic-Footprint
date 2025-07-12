
def get_annual_stats(df, columns, groupby_cols=['year', 'covid_period']):
    agg_dict = {col: ['mean', 'std', 'min', 'max'] for col in columns}
    return df.groupby(groupby_cols).agg(agg_dict).round(2)


def get_monthly_stats(df, value_col):
    monthly = df.groupby(['year', 'month'])[value_col].mean().reset_index()
    return monthly.pivot(index='month', columns='year', values=value_col)


def get_season(month):
    if month in [12, 1, 2]:
        return 'Winter'
    elif month in [3, 4, 5]:
        return 'Spring'
    elif month in [6, 7, 8]:
        return 'Summer'
    else:
        return 'Autumn'


def add_season(df):
    df = df.copy()
    df['season'] = df['month'].apply(get_season)
    return df


def get_seasonal_stats(df, columns):
    agg_dict = {col: 'mean' for col in columns}
    return df.groupby(['year', 'season']).agg(agg_dict).round(2)


def get_monthly_differences(pivot, year1, year2):
    """Returns the difference between two years for each month in a pivot table."""
    return pivot[year2] - pivot[year1]


def get_year_over_year_changes(annual_avg_dict, year_pairs):
    """Returns a dict with changes and percent for given year pairs."""
    changes = {}
    for label, (y1, y2) in year_pairs.items():
        diff = annual_avg_dict[y2] - annual_avg_dict[y1]
        pct = (diff / annual_avg_dict[y1]) * \
            100 if annual_avg_dict[y1] != 0 else 0
        changes[label] = (diff, pct)
    return changes
