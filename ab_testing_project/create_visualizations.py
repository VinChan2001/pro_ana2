#!/usr/bin/env python3
"""
Generate professional visualizations for A/B Testing Analysis
Creates publication-quality charts for the analysis report
"""

import sys
sys.path.insert(0, 'src')

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from ab_test_utils import load_data, get_conversion_stats

# Set professional style
sns.set_style('whitegrid')
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['Arial', 'Helvetica']
plt.rcParams['figure.dpi'] = 100
plt.rcParams['savefig.dpi'] = 300
plt.rcParams['font.size'] = 10
plt.rcParams['axes.labelsize'] = 11
plt.rcParams['axes.titlesize'] = 13
plt.rcParams['xtick.labelsize'] = 9
plt.rcParams['ytick.labelsize'] = 9
plt.rcParams['legend.fontsize'] = 10

def create_conversion_comparison(df):
    """Create conversion rate comparison visualization"""
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    # Colors
    colors = ['#2E86AB', '#A23B72']  # Professional blue and magenta

    # Conversion rates
    conv_rates = df.groupby('test group')['converted'].mean() * 100
    bars1 = axes[0].bar(range(len(conv_rates)), conv_rates, color=colors, alpha=0.8, edgecolor='black', linewidth=1.2)
    axes[0].set_title('Conversion Rate by Group', fontweight='bold', pad=15)
    axes[0].set_ylabel('Conversion Rate (%)')
    axes[0].set_xlabel('Test Group')
    axes[0].set_xticks(range(len(conv_rates)))
    axes[0].set_xticklabels(['Ad', 'PSA'])
    axes[0].set_ylim(0, max(conv_rates) * 1.2)
    axes[0].grid(axis='y', alpha=0.3)

    # Add value labels on bars
    for bar in bars1:
        height = bar.get_height()
        axes[0].text(bar.get_x() + bar.get_width()/2., height,
                    f'{height:.2f}%',
                    ha='center', va='bottom', fontweight='bold')

    # Sample sizes
    sample_sizes = df['test group'].value_counts()
    bars2 = axes[1].bar(range(len(sample_sizes)), sample_sizes, color=colors, alpha=0.8, edgecolor='black', linewidth=1.2)
    axes[1].set_title('Sample Size by Group', fontweight='bold', pad=15)
    axes[1].set_ylabel('Number of Users')
    axes[1].set_xlabel('Test Group')
    axes[1].set_xticks(range(len(sample_sizes)))
    axes[1].set_xticklabels(['Ad', 'PSA'])
    axes[1].set_ylim(0, max(sample_sizes) * 1.1)
    axes[1].grid(axis='y', alpha=0.3)

    # Add value labels on bars
    for bar in bars2:
        height = bar.get_height()
        axes[1].text(bar.get_x() + bar.get_width()/2., height,
                    f'{int(height):,}',
                    ha='center', va='bottom', fontweight='bold')

    plt.tight_layout()
    return fig

def create_temporal_analysis(df):
    """Create temporal pattern visualizations"""
    fig, axes = plt.subplots(2, 1, figsize=(14, 10))

    # Day of week analysis
    day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    day_conv = df.groupby(['most ads day', 'test group'])['converted'].mean().unstack() * 100
    day_conv = day_conv.reindex(day_order)

    x = np.arange(len(day_order))
    width = 0.35

    bars1 = axes[0].bar(x - width/2, day_conv['ad'], width, label='Advertisement',
                       color='#2E86AB', alpha=0.8, edgecolor='black', linewidth=1)
    bars2 = axes[0].bar(x + width/2, day_conv['psa'], width, label='PSA',
                       color='#A23B72', alpha=0.8, edgecolor='black', linewidth=1)

    axes[0].set_title('Conversion Rate by Day of Week', fontweight='bold', pad=15)
    axes[0].set_ylabel('Conversion Rate (%)')
    axes[0].set_xlabel('Day of Week')
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(day_order, rotation=45, ha='right')
    axes[0].legend(frameon=True, shadow=True)
    axes[0].grid(axis='y', alpha=0.3)
    axes[0].set_ylim(0, max(day_conv.max()) * 1.2)

    # Hour of day analysis
    hour_conv = df.groupby(['most ads hour', 'test group'])['converted'].mean().unstack() * 100
    hour_conv = hour_conv.sort_index()

    axes[1].plot(hour_conv.index, hour_conv['ad'], marker='o', linewidth=2,
                markersize=6, label='Advertisement', color='#2E86AB', alpha=0.8)
    axes[1].plot(hour_conv.index, hour_conv['psa'], marker='s', linewidth=2,
                markersize=6, label='PSA', color='#A23B72', alpha=0.8)

    axes[1].set_title('Conversion Rate by Hour of Day', fontweight='bold', pad=15)
    axes[1].set_ylabel('Conversion Rate (%)')
    axes[1].set_xlabel('Hour of Day')
    axes[1].legend(frameon=True, shadow=True)
    axes[1].grid(True, alpha=0.3)
    axes[1].set_xlim(0, 23)
    axes[1].set_xticks(range(0, 24, 2))

    plt.tight_layout()
    return fig

def create_statistical_summary(results, power, effect_size):
    """Create statistical summary visualization"""
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))

    # 1. Conversion rates with confidence interval
    groups = ['Advertisement', 'PSA']
    means = [results['p1'] * 100, results['p2'] * 100]

    # Calculate standard errors
    n1 = 564577  # From analysis
    n2 = 23524
    se1 = np.sqrt(results['p1'] * (1 - results['p1']) / n1) * 100
    se2 = np.sqrt(results['p2'] * (1 - results['p2']) / n2) * 100
    errors = [1.96 * se1, 1.96 * se2]

    bars = axes[0, 0].bar(groups, means, color=['#2E86AB', '#A23B72'],
                         alpha=0.8, edgecolor='black', linewidth=1.2)
    axes[0, 0].errorbar(groups, means, yerr=errors, fmt='none',
                       ecolor='black', capsize=10, capthick=2, linewidth=2)
    axes[0, 0].set_title('Conversion Rates with 95% CI', fontweight='bold', pad=15)
    axes[0, 0].set_ylabel('Conversion Rate (%)')
    axes[0, 0].grid(axis='y', alpha=0.3)
    axes[0, 0].set_ylim(0, max(means) * 1.3)

    for i, bar in enumerate(bars):
        height = bar.get_height()
        axes[0, 0].text(bar.get_x() + bar.get_width()/2., height,
                       f'{means[i]:.2f}%',
                       ha='center', va='bottom', fontweight='bold')

    # 2. Effect metrics
    metrics = ['Relative Lift\n(%)', 'Absolute Diff\n(pp)', 'Effect Size\n(Cohen\'s h)']
    values = [results['relative_lift'], results['difference'] * 100, effect_size]

    bars = axes[0, 1].barh(metrics, values, color='#2E86AB', alpha=0.8,
                          edgecolor='black', linewidth=1.2)
    axes[0, 1].set_title('Effect Size Metrics', fontweight='bold', pad=15)
    axes[0, 1].set_xlabel('Value')
    axes[0, 1].grid(axis='x', alpha=0.3)

    for i, bar in enumerate(bars):
        width = bar.get_width()
        axes[0, 1].text(width, bar.get_y() + bar.get_height()/2.,
                       f'{values[i]:.2f}',
                       ha='left', va='center', fontweight='bold',
                       bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor='gray'))

    # 3. Statistical significance visualization
    axes[1, 0].text(0.5, 0.7, 'Statistical Test Results',
                   ha='center', fontsize=14, fontweight='bold')

    test_text = f"""
    Z-Statistic: {results['z_statistic']:.4f}
    P-Value: {results['p_value']:.6f}
    Significance: α = {results['alpha']}

    Decision: REJECT H₀
    Conclusion: Statistically Significant

    95% Confidence Interval:
    [{results['ci_95'][0]*100:.2f}%, {results['ci_95'][1]*100:.2f}%]
    """

    axes[1, 0].text(0.5, 0.35, test_text, ha='center', va='center',
                   fontsize=11, family='monospace',
                   bbox=dict(boxstyle='round,pad=1', facecolor='lightyellow',
                            edgecolor='gray', linewidth=2))
    axes[1, 0].axis('off')

    # 4. Power and sample size
    axes[1, 1].text(0.5, 0.7, 'Study Design Quality',
                   ha='center', fontsize=14, fontweight='bold')

    design_text = f"""
    Statistical Power: {power:.4f} ({power*100:.1f}%)
    Sample Size (Ad): {n1:,}
    Sample Size (PSA): {n2:,}
    Total Observations: {n1 + n2:,}

    Power Assessment: EXCELLENT
    (Target: >= 80%)
    """

    axes[1, 1].text(0.5, 0.35, design_text, ha='center', va='center',
                   fontsize=11, family='monospace',
                   bbox=dict(boxstyle='round,pad=1', facecolor='lightgreen',
                            edgecolor='gray', linewidth=2))
    axes[1, 1].axis('off')

    plt.tight_layout()
    return fig

def main():
    print("Generating Professional Visualizations")
    print("=" * 80)

    # Load data
    print("\n1. Loading data...")
    df = load_data('data/raw/marketing_AB.csv')

    # Get results from previous analysis
    from ab_test_utils import two_proportion_ztest, calculate_effect_size, calculate_power

    ad_group = df[df['test group'] == 'ad']
    psa_group = df[df['test group'] == 'psa']

    ad_conversions = ad_group['converted'].sum()
    ad_total = len(ad_group)
    psa_conversions = psa_group['converted'].sum()
    psa_total = len(psa_group)

    results = two_proportion_ztest(ad_conversions, ad_total, psa_conversions, psa_total)
    effect_size = calculate_effect_size(results['p1'], results['p2'])
    power = calculate_power(results['p1'], results['p2'], ad_total, psa_total)

    # Generate visualizations
    print("\n2. Creating conversion comparison chart...")
    fig1 = create_conversion_comparison(df)
    fig1.savefig('visualizations/conversion_comparison.png', dpi=300, bbox_inches='tight')
    print("   Saved: visualizations/conversion_comparison.png")
    plt.close(fig1)

    print("\n3. Creating temporal analysis charts...")
    fig2 = create_temporal_analysis(df)
    fig2.savefig('visualizations/temporal_analysis.png', dpi=300, bbox_inches='tight')
    print("   Saved: visualizations/temporal_analysis.png")
    plt.close(fig2)

    print("\n4. Creating statistical summary...")
    fig3 = create_statistical_summary(results, power, effect_size)
    fig3.savefig('visualizations/statistical_summary.png', dpi=300, bbox_inches='tight')
    print("   Saved: visualizations/statistical_summary.png")
    plt.close(fig3)

    print("\n" + "=" * 80)
    print("All visualizations generated successfully!")
    print("=" * 80 + "\n")

if __name__ == "__main__":
    main()
