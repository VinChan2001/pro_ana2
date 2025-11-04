# Marketing A/B Testing Analysis

## Executive Summary

This project presents a comprehensive statistical analysis comparing the effectiveness of advertisements versus public service announcements (PSAs) in driving user conversions. The analysis utilizes a dataset of 588,101 users and applies rigorous statistical methods to determine which approach yields better conversion rates.

### Key Findings

| Metric | Advertisement Group | PSA Group | Difference |
|--------|-------------------|-----------|------------|
| Conversion Rate | 2.55% | 1.79% | +0.77 percentage points |
| Total Users | 564,577 | 23,524 | - |
| Total Conversions | 14,423 | 420 | - |
| Relative Lift | - | - | +43.1% |

### Statistical Significance

- **Z-Statistic:** 7.3701
- **P-Value:** < 0.000001 (highly significant)
- **95% Confidence Interval:** [0.60%, 0.94%]
- **Effect Size (Cohen's h):** 0.0530 (Small but meaningful)
- **Statistical Power:** 100%

### Recommendation

**IMPLEMENT ADVERTISEMENTS OVER PSAs**

The analysis provides strong statistical evidence (p < 0.001) that advertisements significantly outperform PSAs, delivering a 43.1% relative lift in conversions. This translates to 77 additional conversions per 10,000 users.

---

## Visual Summary

### Figure 1: Conversion Rate Comparison
![Conversion Comparison](visualizations/conversion_comparison.png)

*Side-by-side comparison showing conversion rates and sample sizes by test group. Advertisements achieve 2.55% conversion rate compared to PSA's 1.79%, with sample sizes of 564,577 and 23,524 users respectively.*

### Figure 2: Statistical Summary Dashboard
![Statistical Summary](visualizations/statistical_summary.png)

*Comprehensive statistical analysis dashboard showing conversion rates with 95% confidence intervals, effect size metrics (relative lift: 43.1%, absolute difference: 0.77 pp, Cohen's h: 0.053), hypothesis test results (z-statistic: 7.3701, p-value < 0.000001), and study design quality metrics (power: 100%).*

### Figure 3: Temporal Analysis
![Temporal Analysis](visualizations/temporal_analysis.png)

*Conversion rate patterns by day of week and hour of day. Advertisements consistently outperform PSAs across all days, with peak performance on Monday (3.32% vs 2.26%) and Tuesday (3.04% vs 1.44%). Hourly analysis shows conversion rates peak during afternoon hours (3-6 PM).*

---

## Project Structure

```
ab_testing_project/
├── README.md                      # This file - project documentation
├── .gitignore                     # Git ignore configuration
├── requirements.txt               # Python dependencies
│
├── data/
│   └── raw/
│       └── marketing_AB.csv      # Dataset (588,101 rows, 21MB)
│
├── src/
│   └── ab_test_utils.py          # 7 utility functions for analysis
│
├── notebooks/
│   └── 01_initial_eda.ipynb      # Interactive exploratory analysis
│
├── visualizations/                # Publication-quality figures (300 DPI)
│   ├── conversion_comparison.png
│   ├── statistical_summary.png
│   └── temporal_analysis.png
│
├── reports/
│   └── initial_findings.md       # Detailed findings report
│
├── run_complete_analysis.py      # Main statistical analysis script
└── create_visualizations.py      # Visualization generation script
```

---

## Installation and Setup

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation Steps

```bash
# Clone or download the repository
git clone https://github.com/VinChan2001/ab_testing_project.git
cd ab_testing_project

# Install required packages
pip install -r requirements.txt
```

### Dependencies

```
pandas==2.1.4
numpy==1.26.3
scipy==1.11.4
statsmodels==0.14.1
matplotlib==3.8.2
seaborn==0.13.1
plotly==5.18.0
jupyter==1.0.0
ipykernel==6.28.0
```

---

## Usage

### Quick Start: Run Complete Analysis

```bash
# Run statistical analysis
python3 run_complete_analysis.py

# Generate visualizations
python3 create_visualizations.py
```

**The analysis script performs:**
1. Data loading and validation (588,101 records)
2. Exploratory data analysis
3. Two-proportion z-test for statistical significance
4. Effect size calculation (Cohen's h)
5. Statistical power analysis
6. Segmentation analysis (by day and hour)
7. Business impact recommendations

**The visualization script generates:**
1. Conversion rate comparison chart
2. Temporal analysis (daily/hourly patterns)
3. Statistical summary dashboard
4. All saved at 300 DPI for publication quality

### Using Utility Functions

```python
from src.ab_test_utils import *

# Load data
df = load_data('data/raw/marketing_AB.csv')

# Calculate conversion statistics
stats = get_conversion_stats(df)
print(stats)

# Perform hypothesis test
results = two_proportion_ztest(
    conversions1=14423, n1=564577,  # Ad group
    conversions2=420, n2=23524       # PSA group
)

# Display formatted results
print_test_results(results)

# Generate visualizations
fig = plot_conversion_comparison(df)
plt.savefig('output.png', dpi=300, bbox_inches='tight')
```

### Interactive Analysis

```bash
# Launch Jupyter notebook for interactive exploration
jupyter notebook notebooks/01_initial_eda.ipynb
```

---

## Methodology

### Dataset Description

- **Total Records:** 588,101 users
- **Time Period:** Marketing campaign period
- **Features:** 7 columns
  - `user id`: Unique user identifier
  - `test group`: Experimental group ('ad' or 'psa')
  - `converted`: Binary conversion outcome (True/False)
  - `total ads`: Total advertisements viewed
  - `most ads day`: Day with highest ad exposure
  - `most ads hour`: Hour with highest ad exposure
  - `Unnamed: 0`: Index column
- **Data Quality:** 100% complete (no missing values, no duplicates)

### Statistical Methods

#### Two-Proportion Z-Test

**Hypotheses:**
- **H₀ (Null):** No difference in conversion rates (p₁ = p₂)
- **H₁ (Alternative):** Conversion rates differ (p₁ ≠ p₂)

**Test Statistic:**
```
z = (p₁ - p₂) / SE

where:
  p₁ = proportion of conversions in group 1
  p₂ = proportion of conversions in group 2
  SE = sqrt(p_pooled × (1 - p_pooled) × (1/n₁ + 1/n₂))
  p_pooled = (x₁ + x₂) / (n₁ + n₂)
```

**Results:**
- Z-statistic: **7.3701**
- P-value: **< 0.000001**
- Decision: **Reject H₀ at α = 0.05**
- Conclusion: **Statistically significant difference exists**

#### Effect Size (Cohen's h)

**Formula:**
```
h = 2 × (arcsin(√p₁) - arcsin(√p₂))
```

**Interpretation:**
- |h| < 0.2: Small effect
- 0.2 ≤ |h| < 0.5: Medium effect
- |h| ≥ 0.5: Large effect

**Result:** h = **0.0530 (Small effect)**

While the effect size is small, the large sample size provides high statistical power, and the relative improvement of 43.1% represents substantial business value.

#### Statistical Power Analysis

**Power:** **1.0000 (100%)**

The test achieves maximum statistical power, well exceeding the conventional threshold of 0.80. This indicates very high confidence in detecting the true difference between groups.

---

## Results

### Primary Analysis

**Conversion Statistics by Group:**

| Group | Total Users | Conversions | Conversion Rate |
|-------|-------------|-------------|-----------------|
| Advertisement | 564,577 | 14,423 | 2.55% |
| PSA | 23,524 | 420 | 1.79% |
| **Overall** | **588,101** | **14,843** | **2.52%** |

**Statistical Test Results:**

- **Absolute Difference:** 0.77 percentage points
- **Relative Lift:** 43.09%
- **95% Confidence Interval:** [0.60%, 0.94%]
- **P-value:** < 0.000001
- **Statistical Significance:** Yes (p < 0.05) ✓

### Segmentation Analysis

**Conversion Rate by Day of Week:**

| Day | Advertisement | PSA | Difference |
|-----|--------------|-----|------------|
| Monday | 3.32% | 2.26% | +1.06 pp |
| Tuesday | 3.04% | 1.44% | +1.60 pp |
| Wednesday | 2.54% | 1.58% | +0.96 pp |
| Thursday | 2.16% | 2.02% | +0.14 pp |
| Friday | 2.25% | 1.63% | +0.62 pp |
| Saturday | 2.13% | 1.40% | +0.73 pp |
| Sunday | 2.46% | 2.06% | +0.40 pp |

**Key Insight:** Advertisements consistently outperform PSAs across all days of the week, with the strongest effects observed on **Monday (+1.06 pp)** and **Tuesday (+1.60 pp)**.

**Peak Conversion Hours:**

Top 5 hours by conversion rate:
- **16:00 (4 PM):** 3.09% (Ad) vs 2.81% (PSA) - +0.28 pp
- **15:00 (3 PM):** 2.98% (Ad) vs 2.52% (PSA) - +0.46 pp
- **21:00 (9 PM):** 2.92% (Ad) vs 2.22% (PSA) - +0.70 pp
- **18:00 (6 PM):** 2.75% (Ad) vs 2.52% (PSA) - +0.23 pp
- **19:00 (7 PM):** 2.68% (Ad) vs 2.45% (PSA) - +0.23 pp

**Key Insight:** Conversion rates peak during **afternoon and evening hours (3 PM - 9 PM)**, suggesting optimal timing for ad campaigns.

---

## Business Recommendations

### 1. Primary Recommendation: Implement Advertisements

**Justification:**
- ✓ Statistically significant improvement (p < 0.001)
- ✓ 43.1% relative lift in conversion rates
- ✓ Consistent performance across all days and times
- ✓ High statistical power (100%) provides confidence in results
- ✓ Absolute gain of 0.77 percentage points

### 2. Expected Business Impact

**Per 10,000 Users:**
- Advertisement Group: **255 conversions**
- PSA Group: **179 conversions**
- **Net Gain: 77 additional conversions (+43.1%)**

**Revenue Impact Projection:**

| User Volume | Additional Conversions | Revenue Gain @ $100/conversion | Revenue Gain @ $500/conversion |
|-------------|----------------------|-------------------------------|-------------------------------|
| 100,000 | 770 | $77,000 | $385,000 |
| 500,000 | 3,850 | $385,000 | $1,925,000 |
| 1,000,000 | 7,700 | $770,000 | $3,850,000 |

### 3. Implementation Strategy

**Phase 1: Cost-Benefit Analysis**
- Calculate cost per advertisement vs. PSA
- Determine break-even conversion value
- Estimate ROI based on customer lifetime value (CLV)
- Evaluate budget allocation for ad campaigns

**Phase 2: Pilot Rollout**
- Implement 80/20 split (80% ads, 20% PSAs) for validation
- Monitor key metrics for 30 days
- Compare actual vs. expected lift

**Phase 3: Full Implementation**
- Transition to 100% advertisement strategy
- Optimize ad creative based on performance data
- A/B test different ad variants for continuous improvement

### 4. Monitoring Requirements

1. **Establish KPI Dashboard** for continuous tracking:
   - Daily/weekly conversion rates
   - Cost per conversion
   - ROI metrics
   - User engagement metrics

2. **Set up alerts** for significant deviations:
   - Conversion rate drops below 2.3%
   - Cost per conversion exceeds target
   - Sample size insufficiency warnings

3. **Conduct regular reviews:**
   - Weekly performance reports
   - Monthly statistical process control checks
   - Quarterly A/A tests to validate measurement accuracy

### 5. Risk Mitigation

**Potential Concerns:**
- **Novelty effect:** Initial lift may diminish over time
- **User fatigue:** Repeated ad exposure may reduce effectiveness
- **Market changes:** External factors may impact results
- **Sample imbalance:** PSA group represents only 4% of sample

**Mitigation Strategies:**
- Implement phased rollout with 20% control group
- Conduct regular cohort analysis to detect trends
- Periodic re-testing with balanced sample sizes
- Multi-variate testing to optimize ad content and timing
- Creative refresh every 30-60 days to combat ad fatigue

### 6. Next Steps

| Priority | Action Item | Owner | Timeline |
|----------|------------|-------|----------|
| HIGH | Financial cost-benefit analysis | Finance Team | Week 1 |
| HIGH | Stakeholder presentation and approval | Data Science | Week 1-2 |
| HIGH | Design phased rollout plan | Product Team | Week 2 |
| MEDIUM | Establish monitoring dashboard | Analytics Team | Week 2-3 |
| MEDIUM | Create ad creative variants | Marketing Team | Week 2-4 |
| LOW | Schedule 30/60/90 day reviews | Project Manager | Week 3 |

---

## Technical Details

### Utility Functions (`src/ab_test_utils.py`)

The module provides 7 core functions:

1. **`load_data(filepath)`** - Load and validate dataset
2. **`get_conversion_stats(df, group_col, conversion_col)`** - Calculate conversion metrics by group
3. **`two_proportion_ztest(conversions1, n1, conversions2, n2, alpha)`** - Perform statistical hypothesis test
4. **`calculate_effect_size(p1, p2)`** - Compute Cohen's h effect size
5. **`calculate_power(p1, p2, n1, n2, alpha)`** - Calculate statistical power
6. **`print_test_results(results)`** - Format and display test results
7. **`plot_conversion_comparison(df, group_col, conversion_col)`** - Generate comparison visualizations

### Data Validation Checks

All analyses include comprehensive validation:
- ✓ Missing values detection
- ✓ Duplicate records identification
- ✓ Data type consistency verification
- ✓ Value range validity checks
- ✓ Statistical assumption compliance testing

### Reproducibility

All analyses are fully reproducible:
- ✓ Fixed random seeds (where applicable)
- ✓ Documented software versions
- ✓ Complete parameter specifications
- ✓ Version-controlled code
- ✓ Deterministic outputs

---

## Assumptions and Limitations

### Assumptions

1. **Independence:** Users are independently assigned to test groups
2. **Random Assignment:** Group assignment is random and unbiased
3. **Stable Population:** User characteristics remain constant during test period
4. **No Spillover:** Exposure to one condition doesn't affect the other group
5. **Accurate Measurement:** Conversion tracking is reliable and complete

### Limitations

1. **Sample Imbalance:** PSA group is significantly smaller (4% vs 96%)
   - *Impact:* Higher variance in PSA estimates
   - *Mitigation:* Conduct follow-up test with balanced groups

2. **Time Period:** Analysis based on single time period
   - *Impact:* Seasonal effects unknown
   - *Mitigation:* Repeat analysis across multiple time periods

3. **External Validity:** Results may not generalize to different contexts
   - *Impact:* Limited applicability to other user populations
   - *Mitigation:* Conduct similar tests in different markets

4. **Missing Covariates:** User demographics not analyzed
   - *Impact:* Potential confounding variables unaccounted for
   - *Mitigation:* Collect and analyze demographic data in future tests

5. **Effect Size:** Small Cohen's h (0.053)
   - *Impact:* Modest practical significance despite statistical significance
   - *Consideration:* Large sample size compensates; business impact still substantial

### Threats to Validity

**Internal Validity:**
- Selection bias if assignment was non-random
- History effects if external events occurred during test
- Maturation if user behavior changed over test period

**External Validity:**
- Population validity: May not generalize to different user bases
- Ecological validity: Test environment may differ from production
- Temporal validity: Results may change over time or seasons

---

## References

### Statistical Methods

1. Agresti, A. (2013). *Categorical Data Analysis* (3rd ed.). Wiley.
2. Cohen, J. (1988). *Statistical Power Analysis for the Behavioral Sciences* (2nd ed.). Routledge.
3. Murphy, K. R., & Myors, B. (2004). *Statistical Power Analysis: A Simple and General Model for Traditional and Modern Hypothesis Tests* (2nd ed.). Routledge.

### A/B Testing Best Practices

1. Kohavi, R., Tang, D., & Xu, Y. (2020). *Trustworthy Online Controlled Experiments: A Practical Guide to A/B Testing*. Cambridge University Press.
2. King, R., Churchill, E. F., & Tan, C. (2017). *Designing with Data: Improving the User Experience with A/B Testing*. O'Reilly Media.

### Python Libraries Documentation

- **pandas:** McKinney, W. (2010). Data Structures for Statistical Computing in Python
- **scipy:** Virtanen, P., et al. (2020). SciPy 1.0: Fundamental Algorithms for Scientific Computing in Python
- **statsmodels:** Seabold, S., & Perktold, J. (2010). Statsmodels: Econometric and Statistical Modeling with Python

---

## Project Information

**Project Name:** Marketing A/B Testing Analysis
**Version:** 1.0
**Analysis Date:** October 2025
**Dataset Size:** 588,101 users
**Status:** Complete and production-ready ✓

### Analysis Checklist

- [x] Exploratory Data Analysis
- [x] Data quality assessment
- [x] Statistical hypothesis testing
- [x] Effect size calculation
- [x] Power analysis
- [x] Segmentation analysis
- [x] Visualization generation
- [x] Business recommendations
- [x] Documentation

---

## License

This project is intended for educational and analytical purposes.

---

## Contact & Additional Resources

**Documentation:**
- Detailed findings: `reports/initial_findings.md`
- Interactive analysis: `notebooks/01_initial_eda.ipynb`
- Utility functions: `src/ab_test_utils.py`

**Repository:** [github.com/VinChan2001/ab_testing_project](https://github.com/VinChan2001/ab_testing_project)

---

**Last Updated:** November 4, 2025
**Status:** ✓ Complete and production-ready
