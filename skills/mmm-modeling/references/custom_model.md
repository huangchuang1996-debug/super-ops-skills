# Custom Models

When the `MMM` class cannot express your model structure (non-standard hierarchies, spline baselines, custom likelihoods), use PyMC-Marketing components with plain PyMC.

## Standalone Component Usage

```python
import pymc as pm
from pymc_marketing.mmm import GeometricAdstock, LogisticSaturation

adstock = GeometricAdstock(l_max=6)
saturation = LogisticSaturation()

with pm.Model(coords=coords) as custom_mmm:
    channel_data_ = pm.Data("channel_data", channel_scaled, dims=("date", "geo", "channel"))
    adstocked = adstock.apply(channel_data_, dims=("geo", "channel"))
    channel_contribution = saturation.apply(adstocked, dims=("geo", "channel"))
    # ... add intercept, controls, seasonality, likelihood
```

## Trade-offs

| Feature | MMM Class | Custom Model |
|---------|-----------|-------------|
| Built-in scaling | ✅ | Manual |
| `mmm.plot` namespace | ✅ | Manual matplotlib |
| Budget optimization | ✅ | Manual |
| Lift test integration | ✅ | Manual |
| Save/load | ✅ `save()/load()` | Manual with ArviZ |
| Flexibility | Limited by constructor | Unlimited |

## When to Go Custom

- Non-standard hierarchical structures (e.g., brand × channel × geo)
- Spline-based intercepts instead of Fourier seasonality
- Custom likelihoods (Student-t, NegativeBinomial)
- Time-series specific components (AR terms, changepoints)
- Integration with non-media models (demand forecasting, pricing)

---
See also: `model_specification.md`
