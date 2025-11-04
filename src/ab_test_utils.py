"""
Utility functions for A/B Testing Analysis
"""

import pandas as pd
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt
import seaborn as sns


def load_data(filepath='../data/raw/marketing_AB.csv'):
    """
    Load the marketing A/B test dataset

    Parameters:
    -----------
    filepath : str
        Path to the CSV file

    Returns:
    --------
    pd.DataFrame
        Loaded dataset
    """
    df = pd.read_csv(filepath)
    print(f"Data loaded: {df.shape[0]:,} rows × {df.shape[1]} columns")
    return df


def get_conversion_stats(df, group_col='test group', conversion_col='converted'):
    """
    Calculate conversion statistics by group

    Parameters:
    -----------
    df : pd.DataFrame
        Dataset
    group_col : str
        Column name for groups
    conversion_col : str
        Column name for conversions

    Returns:
    --------
    pd.DataFrame
        Conversion statistics by group
    """
    stats_df = df.groupby(group_col)[conversion_col].agg([
        ('total_users', 'count'),
        ('conversions', 'sum'),
        ('conversion_rate', 'mean')
    ])
    stats_df['conversion_rate_%'] = stats_df['conversion_rate'] * 100
    return stats_df


def two_proportion_ztest(conversions1, n1, conversions2, n2, alpha=0.05):
    """
    Perform two-proportion z-test

    Parameters:
    -----------
    conversions1 : int
        Number of conversions in group 1
    n1 : int
        Total users in group 1
    conversions2 : int
        Number of conversions in group 2
    n2 : int
        Total users in group 2
    alpha : float
        Significance level (default: 0.05)

    Returns:
    --------
    dict
        Test results including z-statistic, p-value, and conclusion
    """
    p1 = conversions1 / n1
    p2 = conversions2 / n2

    # Pooled proportion
    p_pool = (conversions1 + conversions2) / (n1 + n2)

    # Standard error
    se = np.sqrt(p_pool * (1 - p_pool) * (1/n1 + 1/n2))

    # Z-statistic
    z_stat = (p1 - p2) / se

    # P-value (two-tailed)
    p_value = 2 * (1 - stats.norm.cdf(abs(z_stat)))

    # Confidence interval
    se_diff = np.sqrt(p1*(1-p1)/n1 + p2*(1-p2)/n2)
    ci_lower = (p1 - p2) - 1.96 * se_diff
    ci_upper = (p1 - p2) + 1.96 * se_diff

    results = {
        'p1': p1,
        'p2': p2,
        'difference': p1 - p2,
        'relative_lift': ((p1 - p2) / p2) * 100 if p2 > 0 else None,
        'z_statistic': z_stat,
        'p_value': p_value,
        'significant': p_value < alpha,
        'alpha': alpha,
        'ci_95': (ci_lower, ci_upper)
    }

    return results


def calculate_effect_size(p1, p2):
    """
    Calculate Cohen's h effect size for proportions

    Parameters:
    -----------
    p1 : float
        Proportion 1
    p2 : float
        Proportion 2

    Returns:
    --------
    float
        Cohen's h effect size
    """
    h = 2 * (np.arcsin(np.sqrt(p1)) - np.arcsin(np.sqrt(p2)))
    return h


def calculate_power(p1, p2, n1, n2, alpha=0.05):
    """
    Calculate statistical power of the test

    Parameters:
    -----------
    p1 : float
        Proportion in group 1
    p2 : float
        Proportion in group 2
    n1 : int
        Sample size group 1
    n2 : int
        Sample size group 2
    alpha : float
        Significance level

    Returns:
    --------
    float
        Statistical power
    """
    from statsmodels.stats.power import zt_ind_solve_power

    effect_size = calculate_effect_size(p1, p2)
    ratio = n2 / n1

    power = zt_ind_solve_power(
        effect_size=effect_size,
        nobs1=n1,
        alpha=alpha,
        ratio=ratio,
        alternative='two-sided'
    )

    return power


def print_test_results(results):
    """
    Pretty print test results

    Parameters:
    -----------
    results : dict
        Results from two_proportion_ztest
    """
    print("=" * 80)
    print("A/B TEST RESULTS")
    print("=" * 80)
    print(f"\nConversion Rates:")
    print(f"  Group 1: {results['p1']*100:.2f}%")
    print(f"  Group 2: {results['p2']*100:.2f}%")
    print(f"  Difference: {results['difference']*100:.2f} percentage points")
    if results['relative_lift']:
        print(f"  Relative Lift: {results['relative_lift']:.2f}%")

    print(f"\nStatistical Test:")
    print(f"  Z-statistic: {results['z_statistic']:.4f}")
    print(f"  P-value: {results['p_value']:.6f}")
    print(f"  Significance Level (α): {results['alpha']}")

    print(f"\n95% Confidence Interval:")
    print(f"  ({results['ci_95'][0]*100:.2f}%, {results['ci_95'][1]*100:.2f}%)")

    print(f"\nConclusion:")
    if results['significant']:
        print(f"  REJECT null hypothesis (p < {results['alpha']})")
        print(f"  There IS a statistically significant difference")
    else:
        print(f"  FAIL TO REJECT null hypothesis (p >= {results['alpha']})")
        print(f"  There is NO statistically significant difference")
    print("=" * 80)


def plot_conversion_comparison(df, group_col='test group', conversion_col='converted'):
    """
    Create visualization comparing conversion rates

    Parameters:
    -----------
    df : pd.DataFrame
        Dataset
    group_col : str
        Column name for groups
    conversion_col : str
        Column name for conversions
    """
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    # Conversion rates
    conv_rates = df.groupby(group_col)[conversion_col].mean() * 100
    conv_rates.plot(kind='bar', ax=axes[0], color=['steelblue', 'coral'])
    axes[0].set_title('Conversion Rate by Group', fontsize=14, fontweight='bold')
    axes[0].set_ylabel('Conversion Rate (%)')
    axes[0].set_xlabel('Group')
    axes[0].tick_params(axis='x', rotation=0)

    # Sample sizes
    sample_sizes = df[group_col].value_counts()
    sample_sizes.plot(kind='bar', ax=axes[1], color=['steelblue', 'coral'])
    axes[1].set_title('Sample Size by Group', fontsize=14, fontweight='bold')
    axes[1].set_ylabel('Number of Users')
    axes[1].set_xlabel('Group')
    axes[1].tick_params(axis='x', rotation=0)

    plt.tight_layout()
    return fig


# Example usage in notebook:
# from src.ab_test_utils import *
# df = load_data()
# stats = get_conversion_stats(df)
# results = two_proportion_ztest(14423, 564577, 420, 23524)
# print_test_results(results)
