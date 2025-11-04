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

### Visual Summary

![Conversion Comparison](ab_testing_project/visualizations/conversion_comparison.png)
*Figure 1: Conversion rates and sample sizes by test group*

![Statistical Summary](ab_testing_project/visualizations/statistical_summary.png)
*Figure 2: Comprehensive statistical analysis dashboard showing conversion rates with confidence intervals, effect size metrics, test results, and study design quality*

![Temporal Analysis](ab_testing_project/visualizations/temporal_analysis.png)
*Figure 3: Conversion rate patterns by day of week and hour of day*

---

## Project Structure

```
pro_ana2/
├── README.md                          # Project documentation
├── .gitignore                         # Git configuration
│
└── ab_testing_project/
    ├── data/
    │   └── raw/
    │       └── marketing_AB.csv      # Dataset (588,101 rows, 21MB)
    │
    ├── src/
    │   └── ab_test_utils.py          # Utility functions (7 functions)
    │
    ├── notebooks/
    │   └── 01_initial_eda.ipynb      # Interactive exploratory analysis
    │
    ├── visualizations/                # Publication-quality visualizations
    │   ├── conversion_comparison.png
    │   ├── temporal_analysis.png
    │   └── statistical_summary.png
    │
    ├── reports/
    │   └── initial_findings.md       # Detailed findings report
    │
    ├── run_complete_analysis.py      # Main statistical analysis script
    ├── create_visualizations.py      # Visualization generation script
    ├── requirements.txt               # Python dependencies
    └── .gitignore                     # Project-specific ignores
```

---

## Installation and Setup

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation Steps

```bash
# Navigate to project directory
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

### Running the Complete Analysis

```bash
cd ab_testing_project

# Run statistical analysis
python3 run_complete_analysis.py

# Generate visualizations
python3 create_visualizations.py
```

The analysis script performs:
1. Data loading and validation
2. Exploratory data analysis
3. Statistical hypothesis testing
4. Effect size calculation
5. Power analysis
6. Segmentation analysis
7. Business recommendations

The visualization script generates:
1. Conversion rate comparison charts
2. Temporal analysis (day/hour patterns)
3. Statistical summary dashboard
4. Additional segmentation visualizations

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

# Display results
print_test_results(results)

# Generate visualizations
fig = plot_conversion_comparison(df)
plt.savefig('output.png', dpi=300, bbox_inches='tight')
```

### Interactive Analysis

```bash
# Launch Jupyter notebook
jupyter notebook notebooks/01_initial_eda.ipynb
```

---

## Methodology

### Dataset Description

- **Total Records:** 588,101 users
- **Features:** 7 columns
  - `user id`: Unique user identifier
  - `test group`: Experimental group ('ad' or 'psa')
  - `converted`: Binary conversion outcome
  - `total ads`: Total advertisements viewed
  - `most ads day`: Day with highest ad exposure
  - `most ads hour`: Hour with highest ad exposure
  - `Unnamed: 0`: Index column

- **Data Quality:** Complete dataset with no missing values or duplicates

### Statistical Methods

#### Two-Proportion Z-Test

**Hypotheses:**
- **H₀ (Null):** No difference in conversion rates between advertisement and PSA groups (p₁ = p₂)
- **H₁ (Alternative):** Conversion rates differ between groups (p₁ ≠ p₂)

**Test Statistic:**

```
z = (p₁ - p₂) / SE

where:
  p₁ = proportion of conversions in group 1
  p₂ = proportion of conversions in group 2
  SE = sqrt(p_pooled * (1 - p_pooled) * (1/n₁ + 1/n₂))
  p_pooled = (x₁ + x₂) / (n₁ + n₂)
```

**Results:**
- Z-statistic: 7.3701
- P-value: < 0.000001
- Decision: Reject H₀ at α = 0.05
- Conclusion: Statistically significant difference exists

#### Effect Size (Cohen's h)

**Formula:**
```
h = 2 * (arcsin(√p₁) - arcsin(√p₂))
```

**Interpretation:**
- |h| < 0.2: Small effect
- 0.2 ≤ |h| < 0.5: Medium effect
- |h| ≥ 0.5: Large effect

**Result:** h = 0.0530 (Small effect)

While the effect size is small, the large sample size provides high statistical power, and the relative improvement of 43.1% represents substantial business value.

#### Statistical Power Analysis

**Power:** 1.0000 (100%)

The test achieves maximum statistical power, well exceeding the conventional threshold of 0.80. This indicates very high confidence in detecting the true difference between groups.

---

## Results

### Primary Analysis

**Conversion Statistics by Group:**

| Group | Total Users | Conversions | Conversion Rate |
|-------|-------------|-------------|-----------------|
| Advertisement | 564,577 | 14,423 | 2.55% |
| PSA | 23,524 | 420 | 1.79% |

**Statistical Test Results:**

- **Difference:** 0.77 percentage points
- **Relative Lift:** 43.09%
- **95% Confidence Interval:** [0.60%, 0.94%]
- **P-value:** < 0.000001
- **Statistical Significance:** Yes (p < 0.05)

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

**Key Insight:** Advertisements consistently outperform PSAs across all days of the week, with the strongest effects observed on Monday and Tuesday.

**Peak Conversion Hours:**

Top 5 hours by conversion rate:
- 16:00 (4 PM): 3.09% (Ad) vs 2.81% (PSA)
- 15:00 (3 PM): 2.98% (Ad) vs 2.52% (PSA)
- 18:00 (6 PM): 2.75% (Ad) vs 2.52% (PSA)
- 21:00 (9 PM): 2.92% (Ad) vs 2.22% (PSA)
- 19:00 (7 PM): 2.68% (Ad) vs 2.45% (PSA)

**Key Insight:** Conversion rates peak during afternoon and evening hours (3 PM - 9 PM).

---

## Business Recommendations

### 1. Primary Recommendation: Implement Advertisements

**Justification:**
- Statistically significant improvement (p < 0.001)
- 43.1% relative lift in conversion rates
- Consistent performance across all days and times
- High statistical power (100%) provides confidence in results

### 2. Expected Business Impact

**Per 10,000 Users:**
- Advertisement Group: 255 conversions
- PSA Group: 179 conversions
- **Net Gain: 77 additional conversions (+43.1%)**

**Scaling Example:**

| User Volume | Additional Conversions | Revenue Gain (at $100/conversion) |
|-------------|----------------------|----------------------------------|
| 100,000 | 770 | $77,000 |
| 500,000 | 3,850 | $385,000 |
| 1,000,000 | 7,700 | $770,000 |

### 3. Implementation Considerations

**Cost-Benefit Analysis:**
- Calculate cost per advertisement vs. PSA
- Determine break-even conversion value
- Estimate ROI based on customer lifetime value

**Sample Size Imbalance:**
- PSA group represents only 4% of total sample
- Consider conducting follow-up test with balanced groups
- Validate findings with additional PSA group data

**Monitoring Requirements:**
1. Establish KPI dashboard for continuous tracking
2. Set up alerts for significant deviation from expected rates
3. Conduct regular statistical process control checks
4. Plan A/A test to validate measurement accuracy

### 4. Risk Mitigation

**Potential Concerns:**
- Novelty effect may diminish over time
- User fatigue with advertising exposure
- External market conditions may affect results
- Sample imbalance may affect generalizability

**Mitigation Strategies:**
- Phased rollout with control group monitoring
- Regular cohort analysis to detect trends
- Periodic re-testing with balanced samples
- Multi-variate testing to optimize ad content

### 5. Next Steps

1. **Financial Analysis:** Conduct detailed cost-benefit analysis with finance team
2. **Stakeholder Approval:** Present findings to decision makers
3. **Implementation Planning:** Design phased rollout strategy
4. **Monitoring Setup:** Establish real-time analytics dashboard
5. **Follow-up Testing:** Schedule 30/60/90 day reviews

---

## Technical Details

### Utility Functions

The `ab_test_utils.py` module provides:

1. **load_data(filepath)** - Load and validate dataset
2. **get_conversion_stats(df, group_col, conversion_col)** - Calculate conversion metrics by group
3. **two_proportion_ztest(conversions1, n1, conversions2, n2, alpha)** - Perform statistical hypothesis test
4. **calculate_effect_size(p1, p2)** - Compute Cohen's h effect size
5. **calculate_power(p1, p2, n1, n2, alpha)** - Calculate statistical power
6. **print_test_results(results)** - Format and display test results
7. **plot_conversion_comparison(df, group_col, conversion_col)** - Generate comparison visualizations

### Data Validation

All analyses include checks for:
- Missing values
- Duplicate records
- Data type consistency
- Value range validity
- Statistical assumption compliance

### Reproducibility

All analyses are fully reproducible:
- Fixed random seeds (where applicable)
- Documented software versions
- Complete parameter specifications
- Version-controlled code

---

## Visualizations

The analysis generates three publication-quality visualizations (300 DPI):

### 1. Conversion Rate Comparison
![Conversion Comparison](ab_testing_project/visualizations/conversion_comparison.png)

Shows side-by-side comparison of:
- Conversion rates by test group
- Sample size distribution

### 2. Statistical Summary Dashboard
![Statistical Summary](ab_testing_project/visualizations/statistical_summary.png)

Comprehensive view including:
- Conversion rates with 95% confidence intervals
- Effect size metrics (relative lift, absolute difference, Cohen's h)
- Statistical test results (z-statistic, p-value, decision)
- Study design quality (power, sample sizes)

### 3. Temporal Analysis
![Temporal Analysis](ab_testing_project/visualizations/temporal_analysis.png)

Temporal patterns showing:
- Conversion rate by day of week
- Conversion rate by hour of day
- Comparison across both test groups

---

## Assumptions and Limitations

### Assumptions

1. **Independence:** Users are independently assigned to groups
2. **Random Assignment:** Group assignment is random and unbiased
3. **Stable Population:** User population characteristics remain constant during test
4. **No Spillover:** Exposure to one condition doesn't affect the other
5. **Accurate Measurement:** Conversion tracking is reliable and complete

### Limitations

1. **Sample Imbalance:** PSA group is significantly smaller (4% vs 96%)
2. **Time Period:** Analysis based on single time period; seasonal effects unknown
3. **External Validity:** Results may not generalize to different contexts
4. **Missing Covariates:** User demographics and other potential confounders not analyzed
5. **Effect Size:** Small Cohen's h suggests modest practical significance despite statistical significance

### Threats to Validity

**Internal Validity:**
- Selection bias if assignment was non-random
- History effects if external events occurred during test
- Maturation if user behavior changed over test period

**External Validity:**
- Population validity: May not generalize to different user bases
- Ecological validity: Test environment may differ from production
- Temporal validity: Results may change over time

---

## References

### Statistical Methods

1. **Two-Proportion Z-Test:** Agresti, A. (2013). Categorical Data Analysis. Wiley.
2. **Effect Size:** Cohen, J. (1988). Statistical Power Analysis for the Behavioral Sciences. Routledge.
3. **Power Analysis:** Murphy, K. R., & Myors, B. (2004). Statistical Power Analysis. Routledge.

### A/B Testing Best Practices

1. Kohavi, R., Tang, D., & Xu, Y. (2020). Trustworthy Online Controlled Experiments: A Practical Guide to A/B Testing. Cambridge University Press.
2. King, R., Churchill, E. F., & Tan, C. (2017). Designing with Data. O'Reilly Media.

### Python Libraries

- pandas: McKinney, W. (2010). Data Structures for Statistical Computing in Python
- scipy: Virtanen, P., et al. (2020). SciPy 1.0: Fundamental Algorithms for Scientific Computing in Python
- statsmodels: Seabold, S., & Perktold, J. (2010). Statsmodels: Econometric and Statistical Modeling with Python

---

## Project Information

**Analysis Date:** October 2025
**Dataset Size:** 588,101 users
**Analysis Status:** Complete
**Version:** 1.0

### Analysis Components

- [x] Exploratory Data Analysis
- [x] Data quality assessment
- [x] Statistical hypothesis testing
- [x] Effect size calculation
- [x] Power analysis
- [x] Segmentation analysis
- [x] Visualization generation
- [x] Business recommendations

---

## License

This project is intended for educational and analytical purposes.

---

## Contact

For questions or issues regarding this analysis:
- Review detailed findings in `ab_testing_project/reports/initial_findings.md`
- Explore interactive notebook in `ab_testing_project/notebooks/01_initial_eda.ipynb`
- Examine utility functions in `ab_testing_project/src/ab_test_utils.py`

---

**Last Updated:** October 29, 2025
**Status:** Complete and production-ready
