# Acid-Test Validation Layer (Model Integrity Report)

The acid-test layer runs *before and after* the MMM to answer one question: **"Is the MMM telling the truth, or is it fitting noise to media variables?"**

This is the weapon against holdco MMMs that overattribute to channels where the agency earns margin.

## Architecture

```
Raw Data
  ↓
┌─────────────────────────────────────────────────┐
│ ACID-TEST BATTERY (pre-model)                   │
│                                                  │
│  1. Baseline Forecast (Holt-Winters / ETS)      │
│  2. Granger Causality (per channel)             │
│  3. VIF Multicollinearity                        │
│  4. Stationarity (ADF)                           │
│  5. Spend Concentration Index                    │
│                                                  │
│  → Produces: pre_model_integrity.json            │
└─────────────────────────────────────────────────┘
  ↓
MMM Fit (PyMC-Marketing or fallback)
  ↓
┌─────────────────────────────────────────────────┐
│ ACID-TEST BATTERY (post-model)                  │
│                                                  │
│  6. Permutation Test (shuffle media, refit)     │
│  7. Baseline Absorption Check                    │
│  8. Leave-One-Channel-Out (LOCO)                │
│  9. ROI Plausibility vs Industry Benchmarks     │
│ 10. Contribution Stability (bootstrap)          │
│                                                  │
│  → Produces: post_model_integrity.json           │
└─────────────────────────────────────────────────┘
  ↓
Model Integrity Report (HTML + PPTX + JSON)
```

## Test Descriptions

### Pre-Model Tests

#### 1. Baseline Forecast (Holt-Winters / ETS)

Fits an exponential smoothing model using ONLY the target variable (no media). If this model explains >85% of variance, the MMM's marginal value is questionable.

```python
from statsmodels.tsa.holtwinters import ExponentialSmoothing

ets_model = ExponentialSmoothing(
    y, trend="add", seasonal="add", seasonal_periods=52
).fit(optimized=True)
ets_pred = ets_model.fittedvalues
ets_r2 = 1 - np.sum((y - ets_pred)**2) / np.sum((y - y.mean())**2)
```

| ETS R² | Interpretation | Risk |
|--------|----------------|------|
| < 0.60 | Media likely contributes meaningfully | Low |
| 0.60-0.85 | Moderate baseline, media may add value | Medium |
| > 0.85 | Most variance is baseline — media attribution fragile | High |

**Key metric**: `media_marginal_r2 = mmm_r2 - ets_r2`. If < 0.05, the MMM adds almost nothing beyond seasonality.

#### 2. Granger Causality

Tests whether media spend *temporally precedes* KPI movement, or just correlates.

```python
from statsmodels.tsa.stattools import grangercausalitytests

for channel in media_cols:
    test_data = pd.DataFrame({"kpi": y, "media": X[channel]})
    result = grangercausalitytests(test_data, maxlag=4, verbose=False)
    # p-value < 0.05 → channel Granger-causes KPI
```

| Result | Interpretation |
|--------|----------------|
| p < 0.05 | Channel spend precedes KPI changes ✅ |
| p ≥ 0.05 | No evidence of causal direction ⚠️ |

Channels that fail Granger should be flagged — their MMM coefficients may be spurious.

#### 3. VIF Multicollinearity

```python
from statsmodels.stats.outliers_influence import variance_inflation_factor

vif_data = X[media_cols]
vif = pd.DataFrame({
    "channel": media_cols,
    "VIF": [variance_inflation_factor(vif_data.values, i) for i in range(len(media_cols))]
})
```

| VIF | Interpretation |
|-----|----------------|
| < 5 | Acceptable |
| 5-10 | Concerning — channels partially confounded |
| > 10 | Severe — MMM cannot separate these channels |

**Holdco red flag**: If TV and digital have VIF > 10, the agency can shift attribution between them at will.

#### 4. Stationarity (Augmented Dickey-Fuller)

```python
from statsmodels.tsa.stattools import adfuller

adf_stat, adf_p, _, _, _, _ = adfuller(y, maxlag=12)
# p < 0.05 → stationary (good for MMM)
# p ≥ 0.05 → unit root, needs differencing or detrending
```

#### 5. Spend Concentration Index

Measures how evenly spend is distributed across time. Highly concentrated (pulsed) spend makes identification harder.

```python
def spend_concentration(x):
    """Herfindahl-like index. 1/n = perfectly even, 1.0 = all in one period."""
    shares = x / x.sum()
    return (shares ** 2).sum()

for channel in media_cols:
    hhi = spend_concentration(X[channel])
    # hhi > 0.1 → concentrated spend, harder to identify
```

### Post-Model Tests

#### 6. Permutation Test

Shuffle each media variable independently, refit, measure R² drop. If R² doesn't drop, the channel's coefficient is spurious.

```python
def permutation_test(mmm, X, y, channel, n_permutations=100):
    """Shuffle one channel, refit, compare R²."""
    original_r2 = compute_r2(mmm, X, y)
    perm_r2s = []
    for _ in range(n_permutations):
        X_perm = X.copy()
        X_perm[channel] = np.random.permutation(X_perm[channel].values)
        # Refit or use posterior predictive with permuted data
        perm_r2 = compute_r2_with_permuted(mmm, X_perm, y)
        perm_r2s.append(perm_r2)
    r2_drop = original_r2 - np.mean(perm_r2s)
    p_value = np.mean([pr2 >= original_r2 for pr2 in perm_r2s])
    return r2_drop, p_value
```

| R² Drop | Interpretation |
|---------|----------------|
| > 0.05 | Channel genuinely contributes |
| 0.01-0.05 | Weak contribution |
| < 0.01 | Channel may be spurious |

#### 7. Baseline Absorption Check

Compares baseline % between the MMM and the Holt-Winters forecast.

```python
mmm_baseline_pct = intercept_contribution / total_predicted
ets_baseline_pct = ets_pred.mean() / y.mean()

absorption_gap = ets_baseline_pct - mmm_baseline_pct
# If gap > 0.15 → MMM is absorbing baseline demand into media channels
```

**Holdco red flag**: If the MMM shows 35% baseline but Holt-Winters shows 70%, the MMM is attributing 35% of *natural demand* to media. This inflates media ROI and justifies the agency's fee.

#### 8. Leave-One-Channel-Out (LOCO)

Remove each channel, refit, measure how much total predicted KPI drops.

```python
for channel in media_cols:
    X_loco = X.drop(columns=[channel])
    # Refit MMM without this channel
    # Compare: if total R² barely changes, channel is redundant
```

#### 9. ROI Plausibility

Compare MMM-derived ROI against industry benchmarks (loaded from context layer).

```python
for channel, roi in mmm_roas.items():
    benchmark_range = industry_benchmarks.get(channel, (0.5, 5.0))
    if roi > benchmark_range[1] * 2:
        flag = "IMPLAUSIBLE_HIGH"
    elif roi < benchmark_range[0] * 0.5:
        flag = "IMPLAUSIBLE_LOW"
```

#### 10. Contribution Stability (Bootstrap)

Resample data with replacement, refit N times, measure coefficient of variation of channel contributions.

```python
# If CV of a channel's contribution share > 0.50 across bootstraps,
# that channel's attribution is unstable and should not drive budget decisions.
```

## Integrity Score

Each test produces a pass/warn/fail. The composite score:

```python
integrity_score = {
    "baseline_independence": ets_r2 < 0.85,          # weight: 20%
    "causal_direction": granger_pass_rate > 0.60,     # weight: 15%
    "multicollinearity": max_vif < 10,                # weight: 15%
    "permutation_validity": min_r2_drop > 0.01,       # weight: 20%
    "baseline_absorption": absorption_gap < 0.15,     # weight: 15%
    "roi_plausibility": all_within_benchmarks,        # weight: 15%
}

total_score = sum(weight * passed for (_, passed), weight
                  in zip(integrity_score.items(), weights))
```

| Score | Rating | Client-Facing Message |
|-------|--------|----------------------|
| > 85% | ✅ High Integrity | "Model passes all validation checks" |
| 70-85% | ⚠️ Moderate | "Model results should be interpreted with caveats" |
| < 70% | ❌ Low Integrity | "Model may not reliably separate media effects" |

## Output Format

The acid-test produces three artifacts:
1. `integrity_report.json` — machine-readable results for API consumers
2. `integrity_report.html` — interactive dashboard with test-by-test results
3. `integrity_slide.pptx` — single executive slide for C-suite decks

---
See also: `context_layer.md`, `diagnostics_benchmarks.md`
