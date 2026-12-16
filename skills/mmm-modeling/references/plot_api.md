# Plot API Reference

All via `mmm.plot` namespace.

| Method | Description |
|--------|-------------|
| `prior_predictive(var=..., hdi_prob=0.85)` | Prior predictive HDI bands |
| `posterior_predictive(var=..., hdi_prob=0.85)` | Posterior predictive HDI bands |
| `residuals_over_time(hdi_prob=...)` | Residuals with HDI bands |
| `residuals_posterior_distribution(aggregation=...)` | Residual distribution |
| `contributions_over_time(var=..., combine_dims=..., hdi_prob=...)` | Contributions over time with HDI |
| `waterfall_components_decomposition(split_by=...)` | Mean component decomposition |
| `channel_contribution_share_hdi(hdi_prob=0.94)` | Channel contribution shares (forest) |
| `posterior_distribution(var=..., plot_dim=...)` | Violin plots of posterior |
| `channel_parameter(param_name=...)` | Posterior of a channel parameter |
| `prior_vs_posterior(var=..., plot_dim=...)` | Prior vs posterior KDE comparison |
| `saturation_scatterplot(original_scale=...)` | Observed spend vs. saturated effect |
| `saturation_curves(curve, original_scale=...)` | Smooth posterior saturation curves |
| `sensitivity_analysis(hue_dim=..., x_sweep_axis=...)` | Counterfactual spend scaling |
| `uplift_curve(hue_dim=...)` | Precomputed uplift curves |
| `marginal_curve(hue_dim=...)` | Precomputed marginal effects |
| `budget_allocation(samples=...)` | Optimal allocation summary |
| `allocated_contribution_by_channel_over_time(samples=...)` | Contributions under optimal allocation |
| `cv_predictions(results)` | Posterior predictive across CV folds |
| `param_stability(results, parameter=...)` | Parameter stability across CV folds |
| `cv_crps(results)` | CRPS scores across CV folds |

---
See also: `media_deep_dive.md`, `budget_optimization.md`
