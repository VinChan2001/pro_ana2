#!/usr/bin/env python3
"""
Complete A/B Testing Analysis Script
Performs comprehensive statistical analysis on Marketing A/B Test data
"""

import sys
sys.path.insert(0, 'src')

from ab_test_utils import (
    load_data,
    get_conversion_stats,
    two_proportion_ztest,
    calculate_effect_size,
    calculate_power,
    print_test_results
)

def main():
    print("\n" + "="*80)
    print("MARKETING A/B TEST - COMPLETE ANALYSIS")
    print("="*80 + "\n")

    # 1. Load Data
    print("Step 1: Loading Data...")
    print("-" * 80)
    df = load_data('data/raw/marketing_AB.csv')
    print()

    # 2. Data Overview
    print("Step 2: Data Overview")
    print("-" * 80)
    print(f"Columns: {df.columns.tolist()}")
    print(f"\nData Types:\n{df.dtypes}")
    print(f"\nSample Data:\n{df.head()}")
    print()

    # 3. Conversion Statistics
    print("Step 3: Conversion Statistics by Group")
    print("-" * 80)
    stats_df = get_conversion_stats(df)
    print(stats_df)
    print()

    # 4. Extract values for hypothesis testing
    print("Step 4: Statistical Hypothesis Testing")
    print("-" * 80)

    # Get conversion data by group
    ad_group = df[df['test group'] == 'ad']
    psa_group = df[df['test group'] == 'psa']

    # Calculate conversions
    ad_conversions = ad_group['converted'].sum()
    ad_total = len(ad_group)
    psa_conversions = psa_group['converted'].sum()
    psa_total = len(psa_group)

    print(f"\nAd Group:")
    print(f"  Total Users: {ad_total:,}")
    print(f"  Conversions: {ad_conversions:,}")
    print(f"  Conversion Rate: {(ad_conversions/ad_total)*100:.2f}%")

    print(f"\nPSA Group:")
    print(f"  Total Users: {psa_total:,}")
    print(f"  Conversions: {psa_conversions:,}")
    print(f"  Conversion Rate: {(psa_conversions/psa_total)*100:.2f}%")
    print()

    # 5. Perform Two-Proportion Z-Test
    print("Step 5: Two-Proportion Z-Test")
    print("-" * 80)
    results = two_proportion_ztest(ad_conversions, ad_total, psa_conversions, psa_total)
    print_test_results(results)
    print()

    # 6. Effect Size
    print("Step 6: Effect Size Analysis")
    print("-" * 80)
    effect_size = calculate_effect_size(results['p1'], results['p2'])
    print(f"Cohen's h Effect Size: {effect_size:.4f}")

    if abs(effect_size) < 0.2:
        effect_interpretation = "Small"
    elif abs(effect_size) < 0.5:
        effect_interpretation = "Medium"
    else:
        effect_interpretation = "Large"

    print(f"Effect Size Interpretation: {effect_interpretation}")
    print()

    # 7. Statistical Power
    print("Step 7: Statistical Power Analysis")
    print("-" * 80)
    try:
        power = calculate_power(results['p1'], results['p2'], ad_total, psa_total)
        print(f"Statistical Power: {power:.4f} ({power*100:.2f}%)")

        if power >= 0.8:
            print("Power is adequate (>= 0.80)")
        else:
            print("WARNING: Power is below recommended threshold (< 0.80)")
    except Exception as e:
        print(f"Could not calculate power: {e}")
    print()

    # 8. Segmentation Analysis
    print("Step 8: Segmentation Analysis")
    print("-" * 80)

    # By day of week
    print("\nConversion Rate by Day of Week:")
    day_conv = df.groupby(['most ads day', 'test group'])['converted'].mean().unstack() * 100
    print(day_conv.round(2))

    # By hour
    print("\nConversion Rate by Hour (Top 5 hours):")
    hour_conv = df.groupby(['most ads hour', 'test group'])['converted'].mean().unstack() * 100
    top_hours = hour_conv.mean(axis=1).nlargest(5)
    print(hour_conv.loc[top_hours.index].round(2))
    print()

    print()

    # 10. Business Recommendations
    print("Step 10: Business Recommendations")
    print("-" * 80)

    # Calculate business impact
    conversions_per_10k_ad = (results['p1'] * 10000)
    conversions_per_10k_psa = (results['p2'] * 10000)
    additional_conversions = conversions_per_10k_ad - conversions_per_10k_psa

    print("\nBusiness Impact Analysis:")
    print(f"  Per 10,000 users:")
    print(f"    - Ad Group: {conversions_per_10k_ad:.0f} conversions")
    print(f"    - PSA Group: {conversions_per_10k_psa:.0f} conversions")
    print(f"    - Additional Conversions with Ads: {additional_conversions:.0f}")
    print(f"  Relative Improvement: {results['relative_lift']:.1f}%")

    print("\nRecommendations:")
    if results['significant']:
        print("  1. IMPLEMENT: Use advertisements over PSAs")
        print("  2. The improvement is statistically significant")
        print(f"  3. Expected lift: {results['relative_lift']:.1f}%")
        print("  4. Conduct cost-benefit analysis to ensure ROI")
        print("  5. Monitor performance continuously after implementation")
        print("  6. Consider A/A testing to validate measurement accuracy")
    else:
        print("  1. INSUFFICIENT EVIDENCE: Cannot recommend ads over PSAs")
        print("  2. Consider running test longer or with more PSA group users")
        print("  3. Re-evaluate test design and sample size")

    print()

    # 11. Summary
    print("="*80)
    print("ANALYSIS COMPLETE")
    print("="*80)
    print("\nKey Outputs:")
    print("  - Statistical test results: p-value = {:.6f}".format(results['p_value']))
    print("  - Effect size (Cohen's h): {:.4f} ({})".format(effect_size, effect_interpretation))
    print("  - Full report available in: reports/initial_findings.md")
    print("\nTo generate visualizations, run:")
    print("  python3 create_visualizations.py")
    print("\n" + "="*80 + "\n")

    return results, stats_df, effect_size

if __name__ == "__main__":
    results, stats, effect_size = main()
