# Budget Optimization

## Setup

```python
from pymc_marketing.mmm.multidimensional import MultiDimensionalBudgetOptimizerWrapper

last_date = pd.Timestamp(X[date_column].max())
start_date = last_date + pd.Timedelta(weeks=1)
end_date = start_date + pd.Timedelta(weeks=12)

optimizer = MultiDimensionalBudgetOptimizerWrapper(
    model=mmm, start_date=str(start_date), end_date=str(end_date),
)
```

## Budget Bounds

```python
import xarray as xr

# Single-geo
budget_bounds = xr.DataArray(
    data=np.array([[0.5, 1.5], [0.3, 2.0], [0.5, 1.5]]) * equal_share,
    dims=["channel", "bound"],
    coords={"channel": channel_columns, "bound": ["lower", "upper"]},
)

# Multi-geo
budget_bounds = xr.DataArray(
    data=np.stack([np.full((n_ch, n_geos), 0.0),
                   np.full((n_ch, n_geos), max_budget)], axis=-1),
    dims=["channel", "geo", "bound"],
    coords={"channel": channel_columns, "geo": geos, "bound": ["lower", "upper"]},
)
```

## Running Optimization

```python
allocation, result = optimizer.optimize_budget(
    budget=budget_per_period,
    budget_bounds=budget_bounds,
    minimize_kwargs={"method": "SLSQP", "options": {"ftol": 1e-4, "maxiter": 10_000}},
)
```

## Response Sampling

```python
response = optimizer.sample_response_distribution(
    allocation_strategy=allocation,
    additional_var_names=["channel_contribution_original_scale"],
    include_last_observations=True, include_carryover=True, noise_level=0.05,
)
```

## Visualization

```python
optimizer.plot.budget_allocation(samples=response)
mmm.plot.allocated_contribution_by_channel_over_time(response)
```

## Advanced Patterns

### Fix Certain Channels
```python
budgets_to_optimize = xr.DataArray(
    data=[True, True, False], dims=["channel"],
    coords={"channel": channel_columns},
)
allocation, result = optimizer.optimize_budget(
    budget=budget_per_period, budget_bounds=budget_bounds,
    budgets_to_optimize=budgets_to_optimize, ...
)
```

### Custom Temporal Distribution (Flighting)
```python
time_weights = np.linspace(1.5, 0.5, n_periods)
time_weights /= time_weights.sum()

budget_distribution = xr.DataArray(
    data=np.tile(time_weights[:, None], (1, len(channel_columns))),
    dims=["date", "channel"], coords={"channel": channel_columns},
)

allocation, result = optimizer.optimize_budget(
    budget=budget_per_period, budget_bounds=budget_bounds,
    budget_distribution_over_period=budget_distribution, ...
)
```

### Custom Constraints
```python
from pymc_marketing.mmm.constraints import Constraint

def tv_ge_2x_radio(budgets_sym, total_budget_sym, optimizer):
    tv_idx = list(channel_columns).index("tv")
    radio_idx = list(channel_columns).index("radio")
    return budgets_sym[tv_idx] - 2 * budgets_sym[radio_idx]

constraint = Constraint(key="tv_ge_2x_radio", constraint_type="ineq",
                        constraint_fun=tv_ge_2x_radio)

allocation, result = optimizer.optimize_budget(
    budget=budget_per_period, budget_bounds=budget_bounds,
    constraints=[constraint], ...
)
```

### Budget Sweep (Efficient Frontier)
```python
budget_levels = np.linspace(50_000, 500_000, 10)
sweep_results = []
for budget in budget_levels:
    alloc, res = optimizer.optimize_budget(budget=budget, budget_bounds=bounds, ...)
    sweep_results.append({"budget": budget, "allocation": alloc, "result": res})
```

### In-Sample Uplift Estimation
```python
X_cf = X.copy()
X_cf["tv"] *= 1.2
X_cf["radio"] *= 0.8
response_cf = mmm.sample_posterior_predictive(X_cf, extend_idata=False, random_seed=42)
uplift = (response_cf["posterior_predictive"]["y"].mean(dim=("chain", "draw"))
          - mmm.idata["posterior_predictive"]["y"].mean(dim=("chain", "draw")))
```

---
See also: `scenario_planning.md`, `media_deep_dive.md`
