# Model Specification

## Table of Contents
- [MMM Constructor Reference](#mmm-constructor-reference)
- [Adstock Transformations](#adstock-transformations)
- [Saturation Transformations](#saturation-transformations)
- [Prior Specification](#prior-specification)
- [Model Config Dictionary](#model-config-dictionary)
- [Multidimensional / Hierarchical Models](#multidimensional--hierarchical-models)
- [Scaling Configuration](#scaling-configuration)
- [Prior Predictive Checks](#prior-predictive-checks)
- [Building the Model](#building-the-model)

## MMM Constructor Reference

```python
from pymc_marketing.mmm.multidimensional import MMM

mmm = MMM(
    date_column="date",
    channel_columns=["tv", "radio", "social"],
    target_column="y",
    adstock=GeometricAdstock(l_max=6),
    saturation=LogisticSaturation(),
    dims=None,                              # tuple[str, ...] for multidimensional
    scaling=None,                           # dict or Scaling object
    model_config=None,                      # dict of Prior objects
    sampler_config=None,                    # dict of sampler kwargs
    control_columns=None,                   # list[str] for control variables
    yearly_seasonality=None,                # int: number of Fourier terms
    adstock_first=True,                     # adstock before saturation
    time_varying_intercept=False,           # bool or HSGPBase
    time_varying_media=False,               # bool or HSGPBase
)
```

| Parameter | Type | Description |
|-----------|------|-------------|
| `date_column` | `str` | Name of the date column |
| `channel_columns` | `list[str]` | Media channel column names |
| `target_column` | `str` | Response variable name (default `"y"`) |
| `adstock` | `AdstockTransformation` | Adstock component |
| `saturation` | `SaturationTransformation` | Saturation component |
| `dims` | `tuple[str, ...] | None` | Dimensions for multidimensional models (e.g., `("geo",)`) |
| `scaling` | `dict | Scaling | None` | How to scale channel/target data |
| `model_config` | `dict | None` | Prior specification for model parameters |
| `control_columns` | `list[str] | None` | Non-media predictor columns |
| `yearly_seasonality` | `int | None` | Number of Fourier pairs for yearly seasonality |
| `time_varying_intercept` | `bool | HSGPBase` | Gaussian process intercept |
| `time_varying_media` | `bool | HSGPBase` | Gaussian process media effects |
| `adstock_first` | `bool` | Apply adstock before saturation (default `True`) |

## Adstock Transformations

### GeometricAdstock

```python
from pymc_marketing.mmm import GeometricAdstock
from pymc_extras.prior import Prior

adstock = GeometricAdstock(l_max=6, normalize=True)

# Custom priors per channel
adstock = GeometricAdstock(
    l_max=6,
    priors={"alpha": Prior("Beta", alpha=2, beta=5, dims="channel")},
)

# Per-channel-per-geo
adstock = GeometricAdstock(
    l_max=6,
    priors={"alpha": Prior("Beta", alpha=2, beta=5, dims=("channel", "geo"))},
)
```

Default prior: `alpha ~ Beta(1, 3)` — favors fast decay.

**l_max rule of thumb**: Max plausible carryover. Weekly: `l_max=6`. Daily: `l_max=14+`. Too large wastes computation; too small truncates real effects.

## Saturation Transformations

### LogisticSaturation (most common)

```python
from pymc_marketing.mmm import LogisticSaturation

saturation = LogisticSaturation(
    priors={
        "lam": Prior("Gamma", alpha=3, beta=1, dims="channel"),
        "beta": Prior("HalfNormal", sigma=spend_shares, dims="channel"),
    },
)
```

`beta` controls max reachable effect per channel. Setting prior proportional to spend shares encodes that higher-spend channels should have proportionally larger effects.

### All Saturation Functions

| Class | Description | Key Priors |
|-------|-------------|------------|
| `LogisticSaturation` | S-shaped logistic (most common) | `lam ~ Gamma(3, 1)`, `beta ~ HalfNormal(2)` |
| `InverseScaledLogisticSaturation` | Inverse-scaled logistic | `lam ~ Gamma(0.5, 1)`, `beta ~ HalfNormal(2)` |
| `MichaelisMentenSaturation` | Enzyme kinetics-inspired | `alpha ~ Gamma(mu=2, sigma=1)`, `lam ~ HalfNormal(1)` |
| `HillSaturation` | Generalized Hill function | `slope ~ HalfNormal(1.5)`, `kappa ~ HalfNormal(1.5)` |
| `HillSaturationSigmoid` | Sigmoid variant of Hill | `sigma ~ HalfNormal(1.5)`, `beta ~ HalfNormal(1.5)` |
| `TanhSaturation` | Hyperbolic tangent | `b ~ HalfNormal(1)`, `c ~ HalfNormal(1)` |
| `TanhSaturationBaselined` | Baselined tanh with offset | `x0, gain, r, beta ~ HalfNormal(1)` |
| `RootSaturation` | Power-law (root) | `alpha ~ Beta(1, 2)`, `beta ~ Gamma(mu=1, sigma=1)` |
| `NoSaturation` | Identity (scaling only) | `beta ~ HalfNormal(1)` |

## Prior Specification

All priors use `pymc_extras.prior.Prior`:

```python
from pymc_extras.prior import Prior

Prior("Normal", mu=0, sigma=1)                              # Simple
Prior("HalfNormal", sigma=0.5, dims="channel")              # With dims
Prior("Beta", alpha=2, beta=5, dims=("channel", "geo"))     # Multiple dims

# Hierarchical (non-centered) via LogNormalPrior
from pymc_marketing.special_priors import LogNormalPrior

LogNormalPrior(
    mean=Prior("Gamma", mu=1.0, sigma=1.0),
    std=Prior("HalfNormal", sigma=1.0),
    dims=("channel", "geo"),
    centered=False,
)
```

## Model Config Dictionary

```python
model_config = {
    "intercept": Prior("Normal", mu=0.2, sigma=0.05),
    "saturation_beta": Prior("HalfNormal", sigma=spend_shares, dims="channel"),
    "gamma_control": Prior("Normal", mu=0, sigma=1, dims="control"),
    "gamma_fourier": Prior("Laplace", mu=0, b=1, dims="fourier_mode"),
    "likelihood": Prior("TruncatedNormal", lower=0, sigma=Prior("HalfNormal", sigma=1)),
}
```

| Key | Description | Default |
|-----|-------------|---------|
| `intercept` | Baseline response | `Normal(mu=0, sigma=2, dims=self.dims)` |
| `saturation_beta` | Per-channel media effect | (from saturation class) |
| `gamma_control` | Control coefficients | `Normal(mu=0, sigma=2, dims=(*dims, "control"))` |
| `gamma_fourier` | Seasonality coefficients | `Laplace(mu=0, b=1, dims=(*dims, "fourier_mode"))` |
| `likelihood` | Observation noise | `Normal(sigma=HalfNormal(sigma=2))` |

## Multidimensional / Hierarchical Models

### Pooling Strategies

**Partial pooling** (recommended):
```python
model_config = {
    "saturation_beta": LogNormalPrior(
        mean=Prior("Gamma", mu=1.0, sigma=1.0),
        std=Prior("HalfNormal", sigma=1.0),
        dims=("channel", "geo"), centered=False,
    ),
}
```

**Full pooling** — same params across all geos:
```python
model_config = {"saturation_beta": Prior("HalfNormal", sigma=spend_shares, dims="channel")}
```

**No pooling** — independent per geo (needs substantial data):
```python
model_config = {"saturation_beta": Prior("HalfNormal", sigma=0.5, dims=("geo", "channel"))}
```

| Strategy | When to Use |
|----------|-------------|
| Partial pooling | Default. Geos share info but can differ. Best with sparse data. |
| Full pooling | All geos behave identically (rare). Simplest model. |
| No pooling | Each geo has abundant data. Risk of overfitting. |

## Scaling Configuration

```python
# Global max across geos (preferred — keeps channels comparable)
scaling_config = {
    "channel": {"method": "max", "dims": ()},
    "target": {"method": "max", "dims": ()},
}

# Per-geo scaling
scaling_config = {
    "channel": {"method": "max", "dims": ("geo",)},
    "target": {"method": "max", "dims": ("geo",)},
}
```

## Prior Predictive Checks

Always run before fitting:
```python
# CRITICAL: call add_original_scale_contribution_variable BEFORE prior predictive
mmm.add_original_scale_contribution_variable(
    var=["channel_contribution", "control_contribution",
         "intercept_contribution", "yearly_seasonality_contribution", "y"]
)
mmm.sample_prior_predictive(X, y, samples=4_000, random_seed=42)
```

Check that prior contributions are not concentrated on a single channel. If one channel dominates, widen `saturation_beta` priors.

## Building the Model

```python
mmm.build_model(X, y)
mmm.graphviz()    # DAG visualization
mmm.table()       # Rich summary table of all variables
```

After building, optionally add lift tests before fitting:
```python
mmm.add_lift_test_measurements(df_lift_test)
```

---
See also: `data_analysis.md`, `model_fit.md`, `lift_test_calibration.md`
