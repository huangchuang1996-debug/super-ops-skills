# Lift Test Calibration

Lift tests resolve causal identification when channels are correlated.

## Adding Lift Tests

```python
# After build_model, before fit
mmm.build_model(X, y)
mmm.add_lift_test_measurements(df_lift_test)
mmm.fit(X=X, y=y, nuts_sampler="nutpie", ...)
```

## Data Format

| Column | Type | Description |
|--------|------|-------------|
| `channel` | str | Channel name (must match `channel_columns`) |
| `x` | float | Spend level during the test |
| `delta_x` | float | Change in spend (test - control) |
| `delta_y` | float | Change in outcome (test - control) |
| `sigma` | float | Standard error of `delta_y` |
| `geo` | str | (Geo-level only) Geographic unit |
| `date` | datetime | (TVP only) Date for time-varying media mapping |

## Example

```python
df_lift = pd.DataFrame({
    "channel": ["tv", "social"],
    "x": [50000, 30000],
    "delta_x": [10000, 5000],
    "delta_y": [25000, 8000],
    "sigma": [5000, 2000],
})
```

## Sigma Estimation

If `sigma` is unavailable from the experiment:
- Use standard error from the experiment's statistical test
- Conservative: `sigma = 0.3 * abs(delta_y)` (30% relative uncertainty)
- From confidence interval: `sigma = (CI_upper - CI_lower) / (2 * 1.96)`

## When to Add Lift Tests

- Channels are highly correlated (VIF > 5)
- Prior and posterior contribution shares are nearly identical (data not informative)
- ROAS estimates seem implausible
- Stakeholders require causal identification

## Calibrated vs Uncalibrated

Compare models with and without lift tests:
```python
# Uncalibrated
mmm_uncal = MMM(...)
mmm_uncal.build_model(X, y)
mmm_uncal.fit(X=X, y=y, ...)

# Calibrated
mmm_cal = MMM(...)
mmm_cal.build_model(X, y)
mmm_cal.add_lift_test_measurements(df_lift)
mmm_cal.fit(X=X, y=y, ...)
```

Lift tests typically narrow posterior uncertainty and resolve channel attribution conflicts.

---
See also: `model_specification.md`, `model_fit.md`
