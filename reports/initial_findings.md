# Initial EDA Findings - Marketing A/B Testing

**Date:** October 21, 2025
**Analyst:** Data Science Team

---

## Executive Summary

Initial analysis of the Marketing A/B Testing dataset reveals a **43% higher conversion rate** for the advertisement group (2.55%) compared to the PSA group (1.79%). The dataset contains 588,101 users with clean data (no missing values) ready for statistical hypothesis testing.

---

## Dataset Overview

### Basic Statistics
- **Total Users:** 588,101
- **Features:** 7 columns
- **Data Quality:** 100% complete (no missing values, no duplicates)
- **Time Period:** Not specified in dataset

### Test Group Distribution
| Group | Users | Percentage | Conversions | Conversion Rate |
|-------|-------|------------|-------------|-----------------|
| Ad | 564,577 | 96.0% | 14,423 | 2.55% |
| PSA | 23,524 | 4.0% | 420 | 1.79% |
| **Total** | **588,101** | **100%** | **14,843** | **2.52%** |

---

## Key Findings

### 1. Conversion Performance

**Primary Insight:** Advertisement group outperforms PSA group

- **Ad Conversion Rate:** 2.55%
- **PSA Conversion Rate:** 1.79%
- **Absolute Difference:** 0.77 percentage points
- **Relative Lift:** 43% increase with ads

**Business Impact:**
- For every 10,000 users:
  - Ads: ~255 conversions
  - PSAs: ~179 conversions
  - **Additional 76 conversions with ads**

### 2. Sample Size & Balance

**Concern:** Highly imbalanced groups
- Ad group is **24x larger** than PSA group
- This may impact:
  - Statistical power
  - Variance in estimates
  - Confidence in PSA group metrics

**Recommendation:** Account for sample size imbalance in statistical tests

### 3. Ad Exposure Patterns

**Total Ads Seen:**
| Metric | Ad Group | PSA Group |
|--------|----------|-----------|
| Mean | 24.8 ads | 24.8 ads |
| Std Dev | 43.8 | 42.9 |
| Min | 1 | 1 |
| Max | 2,065 | 907 |

**Key Insight:** Both groups saw similar number of total ads on average

### 4. Temporal Patterns

**Day of Week Distribution:**
1. Friday: 92,608 users (15.7%)
2. Monday: 87,073 users (14.8%)
3. Sunday: 85,391 users (14.5%)
4. Thursday: 82,982 users (14.1%)
5. Saturday: 81,660 users (13.9%)
6. Wednesday: 80,908 users (13.8%)
7. Tuesday: 77,479 users (13.2%)

**Insight:** Relatively balanced across days, slight Friday peak

**Hour of Day Distribution:**
- **Peak Hours:** 11 AM - 3 PM (noon being highest)
- **Peak Hour:** 1 PM (47,655 users)
- **Low Hours:** Late night/early morning

**Insight:** Clear midday preference for ad exposure

---

## Statistical Observations

### Data Quality Checklist
- [x] No missing values
- [x] No duplicate records
- [x] Appropriate data types
- [x] Reasonable value ranges
- [x] Sufficient sample size

### Assumptions to Verify
- [ ] Independence of observations
- [ ] Random assignment to groups
- [ ] No selection bias
- [ ] Sufficient statistical power
- [ ] No time-based confounders

---

## Recommended Next Steps

### 1. Statistical Hypothesis Testing (Priority: HIGH)
- Formulate formal hypotheses
- Two-proportion z-test
- Calculate p-value and confidence intervals
- Determine statistical significance

### 2. Power Analysis (Priority: HIGH)
- Calculate achieved power
- Determine minimum detectable effect
- Assess confidence in results given imbalanced groups

### 3. Segmentation Analysis (Priority: MEDIUM)
- Conversion by day of week
- Conversion by hour of day
- Conversion by total ads seen
- Look for interaction effects

### 4. Effect Size Calculation (Priority: MEDIUM)
- Calculate Cohen's h
- Determine practical significance
- Compare to industry benchmarks

### 5. Business Impact Analysis (Priority: HIGH)
- Estimate revenue impact
- Cost-benefit analysis
- ROI calculation
- Implementation recommendations

---

## Preliminary Conclusions

### Tentative Findings (Subject to Statistical Validation)
1. **Ads appear more effective than PSAs** (2.55% vs 1.79% conversion)
2. **Sample size is sufficient** for statistical analysis (n > 500k)
3. **Group imbalance requires careful handling** in statistical tests
4. **No data quality issues** that would invalidate analysis

### Open Questions
1. Is the difference statistically significant at α = 0.05?
2. What is the confidence interval for the difference?
3. Are there any confounding variables?
4. Does the effect vary by time of day or week?
5. What is the business justification for the cost of ads vs PSAs?

---

## Visualizations Generated

1. `initial_eda_overview.png` - Four-panel overview:
   - Test group distribution
   - Conversion rates by group
   - Day of week distribution
   - Hour of day distribution

---

## Technical Notes

**Tools Used:**
- Python 3.x
- pandas, numpy (data manipulation)
- matplotlib, seaborn (visualization)

**Data File:**
- Location: `data/raw/marketing_AB.csv`
- Size: ~22 MB
- Format: CSV

**Reproducibility:**
- All analysis code available in `notebooks/01_initial_eda.ipynb`
- Visualizations saved to `visualizations/`

---

**Next Review:** After hypothesis testing completion
