# Diagnostics & Industry Benchmarks

## Convergence Diagnostics

### Critical Checks

| Metric | Target | Critical | Action if Failed |
|--------|--------|----------|------------------|
| Divergences | 0 | 0 | Increase target_accept, tighten priors |
| R-hat | < 1.01 | All params | More samples, check multimodality |
| ESS (bulk) | > 400 | > 800 | More draws, reparameterize |
| ESS (tail) | > 400 | > 800 | More draws |
| BFMI | > 0.3 | > 0.2 | Reparameterize |

### R-hat Interpretation

| R-hat | Status | Action |
|-------|--------|--------|
| < 1.01 | ✅ Converged | Proceed |
| 1.01-1.05 | ⚠️ Marginal | Increase samples |
| > 1.05 | ❌ Not converged | Investigate chains |

## Model Validity

### Posterior Predictive Metrics

| Metric | Target | Notes |
|--------|--------|-------|
| R² | > 0.70 | > 0.80 preferred |
| MAPE | < 20% | < 15% preferred |
| Baseline % | 20-80% | < 20% = overattribution; > 80% = underattribution |
| Durbin-Watson | 1.5-2.5 | < 1.5 = positive autocorrelation |

## Business Logic Guards

### ROI Benchmarks by Channel

| Channel | Expected ROI Range | Flag If |
|---------|-------------------|---------|
| Paid Search (Brand) | 3.0 - 10.0 | > 15x |
| Paid Search (Generic) | 1.5 - 4.0 | > 8x |
| Social Media | 1.0 - 3.0 | > 6x |
| Display/Programmatic | 0.5 - 2.0 | > 4x |
| TV / CTV | 1.0 - 3.0 | > 6x |
| Radio | 0.8 - 2.5 | > 5x |
| OOH | 0.5 - 2.0 | > 4x |
| Email/CRM | 3.0 - 15.0 | > 25x |
| Affiliate | 2.0 - 8.0 | > 15x |

**Sources**: Nielsen, Kantar, Triple Whale, industry meta-analyses. Always search web for current benchmarks specific to country/industry/channel.

### Adstock Typical Values

| Channel | Alpha Range | Half-life |
|---------|------------|-----------|
| TV | 0.7-0.9 | 2-7 weeks |
| Radio | 0.5-0.7 | 1-2 weeks |
| Digital Display | 0.3-0.5 | 0.5-1 week |
| Paid Search | 0.2-0.4 | < 1 week |
| Social | 0.4-0.6 | 1-2 weeks |

Half-life: `ln(0.5) / ln(alpha)`

### Saturation Sanity Checks

| Condition | Issue | Action |
|-----------|-------|--------|
| ec < median_spend | Too quick saturation | Check data scaling |
| ec > 3x max_spend | Never saturates | Review transformation |
| slope > 5 | Unrealistic sharpness | Cap or re-estimate |
| slope < 0.5 | Almost linear | Verify diminishing returns |

## Pre/Post Modeling Checklist

```markdown
## Pre-Modeling
- [ ] Data quality score ≥ 75 (data_validator.py)
- [ ] ≥ 104 weeks of data
- [ ] Media variation CV > 0.3
- [ ] No high multicollinearity (VIF < 5)
- [ ] Prior predictive checks passed
- [ ] Lift tests added (if available)

## Post-Modeling
- [ ] 0 divergences
- [ ] R-hat < 1.01 for all parameters
- [ ] ESS > 400 for all parameters
- [ ] Posterior predictive R² > 0.70
- [ ] Baseline 20-80%
- [ ] Posterior predictive visually reasonable

## Business Validation
- [ ] ROI within industry benchmarks
- [ ] Adstock half-lives reasonable
- [ ] No single channel > 50% contribution
- [ ] Saturation points sensible
- [ ] Prior vs posterior contribution shares differ (data is informative)
```

## Mathematical Formulas

### Adstock (Geometric Decay)
```
AdStock(x_t; α, L) = Σ(s=0 to L)[α^s * x_{t-s}] / Σ(s=0 to L)[α^s]
```

### LogisticSaturation
```
f(x; λ) = 1 - exp(-λx)
```

### Hill Saturation
```
Hill(x; ec, slope) = 1 / (1 + (x/ec)^(-slope))
```

### Full Model
```
KPI_g,t = intercept_g + trend_t + seasonality_t
        + Σ_m[β_g,m * Saturation(Adstock(x_g,m,t))]
        + Σ_c[γ_c * control_c,t] + ε_g,t
```

### ROI
```
ROI_m = incremental_contribution_m / total_spend_m
mROI_m = ∂contribution/∂spend_m |_{current_spend}
```

### Optimality Condition
At optimal allocation: `mROI_1 = mROI_2 = ... = mROI_M` (marginal ROIs equalized)

---
See also: `model_fit.md`, `media_deep_dive.md`
