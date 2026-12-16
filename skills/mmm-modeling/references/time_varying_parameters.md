# Time-Varying Parameters

GP-based time-varying intercept and media multiplier via Hilbert Space Gaussian Processes (HSGP).

## When to Use TVP

Use when residuals show **irregular, non-repeating** temporal variation NOT explained by seasonality, trend, or controls. The GP is for in-sample decomposition; it reverts to prior mean out of sample.

## Configuration

```python
from pymc_marketing.hsgp_kwargs import HSGPKwargs

mmm = MMM(
    ...,
    time_varying_intercept=True,
    time_varying_media=True,
    model_config={
        "intercept_tvp_config": HSGPKwargs(
            m=500, L=188, eta_lam=5.0, ls_mu=5.0, ls_sigma=10.0),
        "media_tvp_config": HSGPKwargs(
            ls_mu=11.0, ls_sigma=5.0),
    },
)
```

## HSGPKwargs Parameters

| Parameter | Description | Typical |
|-----------|-------------|---------|
| `m` | Number of basis functions | 200-500 |
| `L` | Domain extent | ~1.2 × n_time_periods |
| `eta_lam` | GP amplitude scale | 1.0-10.0 |
| `ls_mu` | Length scale mean | 5-20 (weeks) |
| `ls_sigma` | Length scale std | 5-15 |

## Diagnostics

- Check that TVP doesn't absorb media effects (compare contributions with/without TVP)
- Length scale > data length → TVP is essentially constant (unnecessary)
- Length scale < 4 weeks → TVP may be overfitting to noise

## Lift Tests with TVP

When `time_varying_media=True`, include `date` in lift test DataFrame so each measurement maps to the correct `media_temporal_latent_multiplier` time coordinate.

---
See also: `model_specification.md`, `model_fit.md`
