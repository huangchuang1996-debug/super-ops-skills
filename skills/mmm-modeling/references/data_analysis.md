# Data Analysis & Preparation

## Data Format Requirements

### National Model (single geo)
| Column | Type | Required |
|--------|------|----------|
| `date` | datetime | Yes |
| Channel columns (e.g., `tv`, `radio`, `social`) | float (spend) | Yes |
| `y` (target) | float | Yes |
| Control columns | float | Optional |

### Multidimensional (geo-level) — Long Format
| Column | Type | Required |
|--------|------|----------|
| `date` | datetime | Yes |
| `geo` | str/category | Yes |
| Channel columns | float (spend) | Yes |
| `y` (target) | float | Yes |
| Control columns | float | Optional |

**Critical**: Geo data must be in **long format** (one row per date × geo).

## Minimum Data Requirements

| Requirement | Threshold | Rationale |
|-------------|-----------|-----------|
| Time series length | ≥ 104 weeks (2 years) | Capture seasonality cycles |
| Missing values | ≤ 20% per column | Model stability |
| Media spend variation | CV > 0.30 | Identifiability |
| Observations per parameter | ≥ 5 | Avoid overfitting |

## EDA Checklist

1. **Temporal structure**: Weekly frequency, no gaps, consistent geo coverage
2. **Target distribution**: Check skewness → apply log/Box-Cox if highly skewed
3. **Spend patterns**: Continuous vs. pulsed/flighted → informs adstock_first
4. **Correlation matrix**: High multi-collinearity (VIF > 5) → combine or drop channels
5. **Seasonality**: Visual inspection of yearly patterns → set `yearly_seasonality` Fourier terms
6. **Outliers**: Winsorize extreme values (> 3σ) or model with robust likelihood
7. **Structural breaks**: Regime changes (COVID, brand events) → add control dummies

## Spend Share Computation

Spend shares inform `saturation_beta` priors:
```python
spend_shares = X[channel_columns].sum() / X[channel_columns].sum().sum()
# Normalize to use as prior sigma for HalfNormal
spend_shares = spend_shares.values
```

## Pre-Modeling Validation Script

Use `scripts/data_validator.py` for automated checks:
```bash
python scripts/data_validator.py data.csv
```

Returns quality score (0-100). Target ≥ 75 before modeling.

## Transformation Order Decision

| Spend Pattern | Recommended `adstock_first` | Reason |
|--------------|---------------------------|--------|
| Continuous | `True` (default) | Carryover accumulates before saturation |
| Pulsed/Flighted | `False` | Peak effects saturate then decay |
| Mixed | Test both | Compare model fit |

---
See also: `model_specification.md`, `diagnostics_benchmarks.md`
