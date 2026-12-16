# Model Fit & Diagnostics

## Fitting

Always fit on the **full dataset**:
```python
mmm.fit(X=X, y=y, target_accept=0.9, chains=6, draws=800,
        tune=1_500, nuts_sampler="nutpie", random_seed=rng)
mmm.sample_posterior_predictive(X=X, random_seed=rng)
```

## Diagnostics Checklist

### 1. Divergences (must be 0)
```python
mmm.idata["sample_stats"]["diverging"].sum().item()
```

### 2. R-hat (must be < 1.01)
```python
az.summary(data=mmm.idata, var_names=[...])["r_hat"].describe()
```

### 3. Trace plots
```python
az.plot_trace(data=mmm.fit_result, var_names=[...], compact=True)
```

### 4. ESS
```python
az.summary(data=mmm.idata, var_names=[...])["ess_bulk"].describe()
```

### 5. Posterior predictive
```python
mmm.plot.posterior_predictive(hdi_prob=0.94)
mmm.plot.residuals_over_time()
```

## Diagnostic Thresholds

| Metric | Target | Action if Failed |
|--------|--------|------------------|
| Divergences | 0 | Increase target_accept, reparameterize, tighten priors |
| R-hat | < 1.01 | More samples, check multimodality |
| ESS (bulk) | > 400 | More draws, reparameterize |
| ESS (tail) | > 400 | More draws |

## Time-Slice Cross-Validation

For stability assessment **before** the final fit:
```python
from pymc_marketing.mmm.time_slice_cross_validation import TimeSliceCrossValidator

cv = TimeSliceCrossValidator(
    n_init=163, forecast_horizon=12,
    date_column="date", step_size=1,
)
results = cv.run(X, y, sampler_config={...}, yaml_path=...)

cv.plot.param_stability(results, parameter=["adstock_alpha"], dims={...})
cv.plot.cv_predictions(results)
cv.plot.cv_crps(results)
```

**Key**: CV is for assessing stability, NOT for selecting the model. The final model is always fit on all data.

## Common Issues

### High divergences
- Increase `target_accept` (0.9 → 0.95 → 0.99)
- Use more informative priors (especially on saturation params)
- Check for near-zero spend channels → remove or combine

### R-hat > 1.01
- Increase `draws` and `tune`
- Check for multimodality (bimodal trace plots)
- Reparameterize: use non-centered for hierarchical (set `centered=False`)

### Poor in-sample fit
- Add control variables (promotions, competitors, holidays)
- Check `yearly_seasonality` setting (try 3-7 Fourier pairs)
- Consider `time_varying_intercept=True` for irregular trends
- Check target scaling (log transform if heavily skewed)

### Implausible ROAS
- Add lift test calibration (see `lift_test_calibration.md`)
- Check for multicollinearity between channels
- Verify spend data units (impressions vs. dollars)
- Review saturation_beta priors (too wide → unstable)

---
See also: `model_specification.md`, `media_deep_dive.md`, `diagnostics_benchmarks.md`
