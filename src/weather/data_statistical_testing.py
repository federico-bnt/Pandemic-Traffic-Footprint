import numpy as np
from scipy import stats


def perform_t_and_cohens(group1, group2, var_name, name1, name2):
    x1 = group1[var_name].dropna()
    x2 = group2[var_name].dropna()
    n1, n2 = len(x1), len(x2)
    m1, m2 = x1.mean(), x2.mean()
    diff = m2 - m1
    t_stat, p_val = stats.ttest_ind(x1, x2, equal_var=False)
    s1 = x1.var(ddof=1)
    s2 = x2.var(ddof=1)
    pooled_sd = np.sqrt(((n1 - 1)*s1 + (n2 - 1)*s2) / (n1 + n2 - 2))
    cohens_d = diff / pooled_sd
    if abs(cohens_d) < 0.2:
        size = "Negligible"
    elif abs(cohens_d) < 0.5:
        size = "Small"
    elif abs(cohens_d) < 0.8:
        size = "Medium"
    else:
        size = "Large"
    return {
        'group1': name1,
        'group2': name2,
        'variable': var_name,
        'n1': n1,
        'n2': n2,
        'mean1': m1,
        'mean2': m2,
        'mean_diff': diff,
        't_stat': t_stat,
        'p_val': p_val,
        'cohens_d': cohens_d,
        'd_interpretation': size
    }


def print_t_and_cohens_results(all_results):
    """Prints summary of t-test and Cohen's d results in a compact format."""
    for result in all_results:
        name1 = result['group1']
        name2 = result['group2']
        delta = result['mean_diff']
        t = result['t_stat']
        p = result['p_val']
        d = result['cohens_d']
        interpretation = result['d_interpretation']

        significance = "SIGNIFICANT" if p < 0.05 else "NS"
        sign = "+" if delta >= 0 else "-"

        print(f"{name1} vs {name2}: Δ={sign}{abs(delta):.2f}, t={t:.3f}, p={p:.3f} ({significance}), d={abs(d):.3f} ({interpretation})")


def get_yearly_dataframes(df, years):
    return {year: df[df['year'] == year] for year in years}


def define_comparisons(year_dfs, year_labels):
    """
    year_dfs: dict {year: dataframe}
    year_labels: dict {year: label}
    Returns list of tuples: (df1, df2, label1, label2)
    """
    keys = list(year_dfs.keys())
    return [
        (year_dfs[keys[0]], year_dfs[keys[1]],
         year_labels[keys[0]], year_labels[keys[1]]),
        (year_dfs[keys[1]], year_dfs[keys[2]],
         year_labels[keys[1]], year_labels[keys[2]]),
        (year_dfs[keys[0]], year_dfs[keys[2]],
         year_labels[keys[0]], year_labels[keys[2]])
    ]


def run_all_t_and_cohens(comparisons, variables):
    all_results = []
    for var in variables:
        for g1, g2, n1, n2 in comparisons:
            res = perform_t_and_cohens(g1, g2, var, n1, n2)
            all_results.append(res)
    return all_results


def save_summary(summary_df, phenomenon):
    """
    Saves a summary DataFrame to the directory with the phenomenon as prefix.

    Parameters
    ----------
    summary_df : pd.DataFrame
        The summary DataFrame to save.
    phenomenon : str
        The phenomenon prefix (e.g., 'air', 'precipitation', 'wind_speed').
    """
    file_name = f"../../../results/weather_eda/{phenomenon}_t_and_cohens_summary.csv"
    summary_df.to_csv(file_name, index=False)
    print(f"\nSummary saved to {file_name}")
