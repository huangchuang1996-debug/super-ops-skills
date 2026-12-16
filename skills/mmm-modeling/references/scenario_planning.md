# Scenario Planning (Meridian-Inspired)

Forward-looking budget optimization patterns adapted from Google Meridian's Scenario Planner for use with PyMC-Marketing. These patterns go beyond single-point optimization to enable interactive, multi-scenario planning.

## Core Concepts (from Meridian)

| Concept | Meridian Definition | PyMC-Marketing Equivalent |
|---------|-------------------|--------------------------|
| Fixed budget | Optimal allocation at given budget | `optimize_budget(budget=X)` |
| Flexible budget | Max budget at target ROI | Custom sweep (see below) |
| Spend shift ratio | Min/max % change from historical | `budget_bounds` as ratio of historical |
| Flighting | Temporal spend distribution | `budget_distribution_over_period` |
| Incremental outcome | Counterfactual vs. no-spend | `mmm.incrementality.compute_incremental_contribution()` |
| Cost per media unit | CPM/CPC sensitivity | Rescale channel data before re-evaluation |

**Key Meridian insight**: MMM forecasts *incremental* outcome, not total outcome. Control variables and temporal effects cancel in the counterfactual difference. This means scenario planning should focus on incremental contribution, not total KPI prediction.

## Pattern 1: Fixed Budget Optimization

Find optimal allocation for a given budget:
```python
allocation, result = optimizer.optimize_budget(
    budget=1_000_000,
    budget_bounds=bounds,
    minimize_kwargs={"method": "SLSQP", "options": {"ftol": 1e-4, "maxiter": 10_000}},
)
response = optimizer.sample_response_distribution(
    allocation_strategy=allocation, include_carryover=True)
```

## Pattern 2: Flexible Budget (Target ROI)

Find maximum budget that maintains a target ROAS. PyMC-Marketing doesn't have a direct `target_roi` parameter, so implement via binary search:

```python
def find_max_budget_at_target_roas(optimizer, bounds, target_roas,
                                     budget_range=(100_000, 5_000_000), tol=10_000):
    """Binary search for max budget maintaining target ROAS."""
    low, high = budget_range

    while high - low > tol:
        mid = (low + high) / 2
        alloc, res = optimizer.optimize_budget(budget=mid, budget_bounds=bounds,
            minimize_kwargs={"method": "SLSQP", "options": {"ftol": 1e-4}})

        # Sample response and compute ROAS
        resp = optimizer.sample_response_distribution(
            allocation_strategy=alloc, include_carryover=True)
        total_contrib = resp["posterior_predictive"]["y"].sum(dim="date").mean(dim=("chain", "draw"))
        roas = total_contrib.item() / mid

        if roas >= target_roas:
            low = mid  # Can afford more budget
        else:
            high = mid  # Budget too high, ROAS drops below target

    return low
```

## Pattern 3: Budget Sweep (Efficient Frontier)

Evaluate optimal response across budget levels to identify diminishing returns:

```python
import pandas as pd

budget_levels = np.linspace(200_000, 2_000_000, 15)
frontier = []

for budget in budget_levels:
    alloc, res = optimizer.optimize_budget(budget=budget, budget_bounds=bounds,
        minimize_kwargs={"method": "SLSQP", "options": {"ftol": 1e-4, "maxiter": 10_000}})
    resp = optimizer.sample_response_distribution(
        allocation_strategy=alloc, include_carryover=True)

    total_response = resp["posterior_predictive"]["y"].sum(dim="date")
    mean_resp = total_response.mean(dim=("chain", "draw")).item()
    hdi = az.hdi(total_response, hdi_prob=0.90)

    # Channel allocation breakdown
    ch_alloc = {ch: alloc.sel(channel=ch).sum().item() for ch in channel_columns}

    frontier.append({
        "budget": budget,
        "expected_response": mean_resp,
        "roas": mean_resp / budget,
        "hdi_low": hdi.values[0],
        "hdi_high": hdi.values[1],
        **ch_alloc,
    })

frontier_df = pd.DataFrame(frontier)
```

**Interpretation**: The point where the efficient frontier curve flattens is the budget saturation point — spending beyond this yields minimal incremental return.

## Pattern 4: Multi-Scenario Comparison

Create named scenarios for stakeholder comparison:

```python
scenarios = {
    "Conservative": {
        "budget": 800_000,
        "bounds_multiplier": (0.8, 1.2),  # ±20% from current
    },
    "Moderate": {
        "budget": 1_000_000,
        "bounds_multiplier": (0.5, 1.5),  # ±50%
    },
    "Aggressive": {
        "budget": 1_500_000,
        "bounds_multiplier": (0.3, 2.0),  # wide reallocation
    },
}

results = {}
for name, config in scenarios.items():
    lo, hi = config["bounds_multiplier"]
    scenario_bounds = xr.DataArray(
        data=np.array([[lo, hi]] * len(channel_columns)) * equal_share,
        dims=["channel", "bound"],
        coords={"channel": channel_columns, "bound": ["lower", "upper"]},
    )
    alloc, res = optimizer.optimize_budget(
        budget=config["budget"], budget_bounds=scenario_bounds,
        minimize_kwargs={"method": "SLSQP", "options": {"ftol": 1e-4}},
    )
    resp = optimizer.sample_response_distribution(
        allocation_strategy=alloc, include_carryover=True)
    results[name] = {"allocation": alloc, "response": resp, "config": config}
```

## Pattern 5: Cost-Per-Media-Unit Sensitivity

When CPM/CPC is expected to change, re-evaluate without refitting:

```python
def evaluate_cpm_change(mmm, X, channel, cpm_multiplier):
    """What happens if CPM for a channel increases/decreases?"""
    X_modified = X.copy()
    # Same budget buys fewer impressions → lower spend-equivalent
    X_modified[channel] = X_modified[channel] / cpm_multiplier
    resp = mmm.sample_posterior_predictive(X_modified, extend_idata=False, random_seed=42)
    return resp

# CPM increases 30% on social → same budget buys fewer units
resp_high_cpm = evaluate_cpm_change(mmm, X, "social", 1.3)
```

## Pattern 6: Quarterly/Monthly Planning Horizon

Adapt Meridian's time-breakdown approach:

```python
import pandas as pd

planning_start = pd.Timestamp("2026-01-01")
quarters = pd.date_range(planning_start, periods=4, freq="QS")

quarterly_plans = []
for q_start in quarters:
    q_end = q_start + pd.offsets.QuarterEnd()
    q_optimizer = MultiDimensionalBudgetOptimizerWrapper(
        model=mmm, start_date=str(q_start), end_date=str(q_end))

    alloc, res = q_optimizer.optimize_budget(
        budget=quarterly_budget, budget_bounds=bounds,
        minimize_kwargs={"method": "SLSQP", "options": {"ftol": 1e-4}})

    quarterly_plans.append({
        "quarter": f"Q{(q_start.month-1)//3 + 1} {q_start.year}",
        "allocation": alloc, "start": q_start, "end": q_end,
    })
```

## Pattern 7: Spend Shift Ratio Bounds (Meridian Style)

Express bounds as % shift from historical spend rather than absolute values:

```python
def meridian_style_bounds(historical_spend, min_shift=0.3, max_shift=0.3):
    """
    Meridian convention: min_shift=0.3 means spend can decrease by 30%.
    max_shift=0.3 means spend can increase by 30%.
    """
    lower = (1 - min_shift) * historical_spend
    upper = (1 + max_shift) * historical_spend
    return xr.DataArray(
        data=np.stack([lower.values, upper.values], axis=-1),
        dims=["channel", "bound"],
        coords={"channel": historical_spend.index.tolist(), "bound": ["lower", "upper"]},
    )

historical = X[channel_columns].sum()
bounds = meridian_style_bounds(historical, min_shift=0.5, max_shift=1.0)
```

## Reporting Template

Generate a scenario comparison table for stakeholder decks:

| Scenario | Budget | ROAS | Incremental KPI | Top Channel | Reallocation |
|----------|--------|------|----------------|-------------|-------------|
| Conservative | $800K | 2.8x | 2.24M | Search 35% | ±20% |
| Moderate | $1.0M | 2.4x | 2.40M | Search 30% | ±50% |
| Aggressive | $1.5M | 1.9x | 2.85M | Social 28% | Wide |

Use `scripts/report_generator.py` to produce HTML reports or `mmm.plot` methods for inline visualizations.

---
See also: `budget_optimization.md`, `media_deep_dive.md`
