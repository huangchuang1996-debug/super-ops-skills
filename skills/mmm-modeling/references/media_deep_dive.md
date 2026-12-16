# Media Deep Dive: Contributions, ROAS, and Diagnostics

## Channel Contributions Over Time

```python
mmm.plot.contributions_over_time(
    var=["channel_contribution_original_scale",
         "control_contribution_original_scale",
         "intercept_contribution_original_scale"],
    combine_dims=True, hdi_prob=0.94,
)
```

### Original Scale Contributions

**CRITICAL**: Call `add_original_scale_contribution_variable` BEFORE `sample_posterior_predictive`:
```python
mmm.add_original_scale_contribution_variable(
    var=["channel_contribution", "control_contribution",
         "intercept_contribution", "yearly_seasonality_contribution", "y"]
)
mmm.sample_posterior_predictive(X=X, random_seed=rng)
```

Without this, `*_original_scale` variables will NOT exist.

## Waterfall Decomposition

```python
mmm.plot.waterfall_components_decomposition()
```

## ROAS Computation

### Element-wise (quick approximation)
```python
channel_contrib = mmm.idata["posterior"]["channel_contribution_original_scale"]
sum_dims = ["date"] + (["geo"] if "geo" in channel_contrib.dims else [])
contrib_total = channel_contrib.sum(dim=sum_dims)

spend_xr = xr.DataArray(X[channel_columns].sum().values,
                         dims=["channel"], coords={"channel": channel_columns})
roas_samples = contrib_total / spend_xr
az.plot_forest(roas_samples, combined=True, hdi_prob=0.94)
```

### Incremental (preferred — accounts for adstock carryover)
```python
roas = mmm.incrementality.contribution_over_spend(frequency="all_time")
az.plot_forest(roas, combined=True)
```

## Incremental Analysis (`mmm.incrementality`)

Counterfactual analysis that correctly handles adstock carryover. **Preferred approach**.

| Method | Description |
|--------|-------------|
| `compute_incremental_contribution(frequency, ...)` | Raw incremental contribution per channel |
| `contribution_over_spend(frequency, ...)` | ROAS (contribution / spend) |
| `spend_over_contribution(frequency, ...)` | CAC (spend / contribution) |
| `marginal_contribution_over_spend(frequency, ..., spend_increase_pct=0.01)` | Marginal efficiency at current spend |

```python
# Total vs Marginal ROAS
total_roas = mmm.incrementality.contribution_over_spend(frequency="all_time")
marginal_roas = mmm.incrementality.marginal_contribution_over_spend(
    frequency="all_time", spend_increase_pct=0.01)
```

**Total ROAS**: Overall return per dollar. **Marginal ROAS**: Return on the *next* dollar — directly informs reallocation.

## Saturation Curves

### Scatterplot (direct/marginal)
```python
mmm.plot.saturation_scatterplot(original_scale=True)
```
Shows actual spend vs. saturated effect at each observed time point.

### Smooth posterior curves
```python
curve = mmm.saturation.sample_curve(mmm.idata.posterior, max_value=2)
mmm.plot.saturation_curves(curve, original_scale=True)
```

## Sensitivity Analysis

Counterfactual response under spend scaling:
```python
sweeps = np.linspace(0, 1.5, 16)
mmm.sensitivity.run_sweep(
    sweep_values=sweeps, var_input="channel_data",
    var_names="channel_contribution_original_scale", extend_idata=True,
)
mmm.plot.sensitivity_analysis(hue_dim="channel", x_sweep_axis="relative")
```

**Interpretation**: Slope at x=1.0 (current spend) = marginal efficiency. Flat = saturated.

## Channel Contribution Share

```python
mmm.plot.channel_contribution_share_hdi(hdi_prob=0.94)
```

Compare prior vs posterior shares to assess data informativeness. If identical → channels not identifiable → add lift tests.

## Summary DataFrames

```python
mmm.summary.posterior_predictive()
mmm.summary.contributions()
mmm.summary.roas()
mmm.summary.channel_spend()
mmm.summary.saturation_curves()
mmm.summary.adstock_curves()
mmm.summary.total_contribution()
mmm.summary.change_over_time()
```

---
See also: `budget_optimization.md`, `lift_test_calibration.md`, `plot_api.md`
