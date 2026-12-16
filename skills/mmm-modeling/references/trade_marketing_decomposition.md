# Trade Marketing Decomposition Framework

Separates media-driven sales from trade-driven sales and base demand. This is the layer that exposes the attribution gap holdco MMMs hide.

## The Problem

Standard MMMs model: `KPI = baseline + Σ(media) + ε`

Reality for most brands: `KPI = base_demand + media_driven + trade_driven + interaction + unexplained`

Trade marketing (promotions, distributor incentives, shelf placement, co-op programs) drives 40-60% of CPG/FMCG sales but is either omitted or reduced to a binary control variable in agency MMMs. This systematically overattributes to media.

## Flexible Data Schema

Since client data varies wildly, the schema adapts to what's available:

```python
TRADE_VARIABLES = {
    # Tier 1: Almost always available
    "promo_flag": {
        "type": "binary",
        "description": "Was a promotion active?",
        "functional_form": "step",
        "availability": "high",
    },
    "promo_depth": {
        "type": "continuous",
        "description": "Discount depth (% off or absolute)",
        "functional_form": "linear_with_ceiling",
        "availability": "high",
    },
    "price_index": {
        "type": "continuous",
        "description": "Price relative to category average or competitor",
        "functional_form": "log_linear",
        "availability": "high",
    },

    # Tier 2: Often available for CPG/FMCG
    "distribution_acv": {
        "type": "continuous",
        "description": "All Commodity Volume — % of stores carrying the product",
        "functional_form": "log_linear",
        "availability": "medium",
    },
    "weighted_distribution": {
        "type": "continuous",
        "description": "Distribution weighted by store revenue",
        "functional_form": "log_linear",
        "availability": "medium",
    },
    "feature_flag": {
        "type": "binary",
        "description": "Featured in retailer circular/flyer",
        "functional_form": "step_with_decay",
        "availability": "medium",
    },
    "display_flag": {
        "type": "binary",
        "description": "End-cap or special display placement",
        "functional_form": "step",
        "availability": "medium",
    },

    # Tier 3: Available for sophisticated clients
    "sell_in_volume": {
        "type": "continuous",
        "description": "Volume shipped to distributors/retailers",
        "functional_form": "linear",
        "availability": "low",
    },
    "shelf_share": {
        "type": "continuous",
        "description": "Share of shelf space vs competitors",
        "functional_form": "log_linear",
        "availability": "low",
    },
    "pos_sell_out": {
        "type": "continuous",
        "description": "Point-of-sale actual consumer purchases",
        "functional_form": "target_variable",
        "availability": "low",
    },
    "trade_spend": {
        "type": "continuous",
        "description": "Total trade marketing investment",
        "functional_form": "hill_saturation",
        "availability": "low",
    },
    "ppa_price_per_agreement": {
        "type": "continuous",
        "description": "Price-per-agreement with retailer/distributor",
        "functional_form": "linear",
        "availability": "low",
    },
    "co_op_spend": {
        "type": "continuous",
        "description": "Co-operative advertising with retailers",
        "functional_form": "linear_with_ceiling",
        "availability": "low",
    },

    # Tier 4: Best-in-class data infrastructure
    "store_visits": {
        "type": "continuous",
        "description": "Foot traffic or store visit data",
        "functional_form": "funnel_input",
        "availability": "rare",
    },
    "digital_to_store": {
        "type": "continuous",
        "description": "Online-influenced offline purchases",
        "functional_form": "funnel_input",
        "availability": "rare",
    },
    "shopper_marketing_spend": {
        "type": "continuous",
        "description": "In-store marketing investment",
        "functional_form": "linear_with_ceiling",
        "availability": "rare",
    },
}
```

## Functional Forms

Trade variables need different response functions than media:

### Step Function (promotions)
```python
def step_response(promo_flag, lift_magnitude):
    """Promotion drives instant volume lift, no carryover."""
    return promo_flag * lift_magnitude
```

### Linear with Ceiling (trade spend)
```python
def linear_with_ceiling(x, slope, ceiling):
    """Linear response that caps at a maximum effect."""
    return np.minimum(slope * x, ceiling)
```

### Step with Decay (features/displays)
```python
def step_with_decay(flag, lift, decay, max_lag=4):
    """Promotion lifts then decays — like adstock but typically faster."""
    result = np.zeros_like(flag, dtype=float)
    for t in range(len(flag)):
        if flag[t]:
            for s in range(min(max_lag, len(flag) - t)):
                result[t + s] += lift * (decay ** s)
    return result
```

### Log-Linear (distribution/price)
```python
def log_linear_response(x, elasticity):
    """Log-linear price/distribution elasticity."""
    return elasticity * np.log(x)
```

## Model Specification with Trade Variables

### In PyMC-Marketing (as control variables with informed priors)

```python
# Trade variables as controls with domain-informed priors
model_config = {
    # Media priors (from context layer)
    "saturation_beta": Prior("HalfNormal", sigma=spend_shares, dims="channel"),

    # Trade control priors — these are NOT saturated, they're linear/step
    "gamma_control": Prior("Normal", mu=trade_prior_means, sigma=trade_prior_sds, dims="control"),
}

# Control columns include trade variables
control_columns = ["promo_depth", "price_index", "distribution_acv", "feature_flag"]
```

### Custom Model (when trade needs its own response curves)

For sophisticated decomposition where trade variables need non-linear treatment beyond what `control_columns` supports:

```python
import pymc as pm
from pymc_marketing.mmm import GeometricAdstock, LogisticSaturation

with pm.Model(coords=coords) as trade_mmm:
    # --- Media component (standard) ---
    channel_data_ = pm.Data("channel_data", channel_scaled, dims=("date", "channel"))
    adstocked = adstock.apply(channel_data_, dims=("channel",))
    media_contribution = saturation.apply(adstocked, dims=("channel",))
    total_media = pm.math.sum(media_contribution, axis=-1)

    # --- Trade component (custom response curves) ---
    promo_depth = pm.Data("promo_depth", promo_data, dims=("date",))
    promo_beta = pm.HalfNormal("promo_beta", sigma=0.5)
    promo_ceiling = pm.HalfNormal("promo_ceiling", sigma=2.0)
    trade_promo = pm.math.minimum(promo_beta * promo_depth, promo_ceiling)

    price_idx = pm.Data("price_index", price_data, dims=("date",))
    price_elasticity = pm.Normal("price_elasticity", mu=-1.5, sigma=0.5)  # Negative = higher price → lower sales
    trade_price = price_elasticity * pm.math.log(price_idx)

    dist_acv = pm.Data("distribution_acv", acv_data, dims=("date",))
    dist_elasticity = pm.HalfNormal("dist_elasticity", sigma=0.5)
    trade_dist = dist_elasticity * pm.math.log(dist_acv)

    total_trade = trade_promo + trade_price + trade_dist

    # --- Interaction: media × trade ---
    interaction_beta = pm.Normal("interaction_beta", mu=0, sigma=0.1)
    interaction = interaction_beta * total_media * trade_promo

    # --- Baseline ---
    intercept = pm.Normal("intercept", mu=0.5, sigma=0.1)
    # + trend + seasonality as needed

    # --- Likelihood ---
    mu = intercept + total_media + total_trade + interaction
    sigma = pm.HalfNormal("sigma", sigma=0.5)
    y_obs = pm.Normal("y", mu=mu, sigma=sigma, observed=y_scaled, dims=("date",))
```

## Decomposition Output

The framework produces a four-way decomposition:

```
┌──────────────────────────────────────────────┐
│              TOTAL KPI (100%)                │
├──────────────────────────────────────────────┤
│                                              │
│  ┌────────────┐  ┌────────────┐              │
│  │ Base Demand│  │ Media-     │              │
│  │ (Intercept │  │ Driven     │              │
│  │ + Trend +  │  │ Sales      │              │
│  │ Seasonality│  │            │              │
│  │ )          │  │ TV: 8%     │              │
│  │            │  │ Digital: 5%│              │
│  │ 55%        │  │ Social: 3% │              │
│  │            │  │ Search: 4% │              │
│  │            │  │            │              │
│  │            │  │ Total: 20% │              │
│  └────────────┘  └────────────┘              │
│                                              │
│  ┌────────────┐  ┌────────────┐              │
│  │ Trade-     │  │ Interaction│              │
│  │ Driven     │  │ (Media ×   │              │
│  │ Sales      │  │ Trade)     │              │
│  │            │  │            │              │
│  │ Promo: 10% │  │ 3%         │              │
│  │ Price: 5%  │  │            │              │
│  │ Dist: 7%   │  │            │              │
│  │            │  │            │              │
│  │ Total: 22% │  │            │              │
│  └────────────┘  └────────────┘              │
│                                              │
└──────────────────────────────────────────────┘
```

## KPI Adaptation by Industry

| Industry | Primary KPI | Trade Variables | Typical Split |
|----------|-------------|-----------------|---------------|
| CPG/FMCG | Sales volume | Promo, price, ACV, display | Base 60%, Media 15%, Trade 22%, Interaction 3% |
| Automotive | Leads/test drives | Dealer incentives, financing rate | Base 35%, Media 30%, Trade 25%, Interaction 10% |
| Retail | Revenue | Markdowns, loyalty, store events | Base 45%, Media 20%, Trade 30%, Interaction 5% |
| QSR | Transactions | Menu price, LTO, delivery promos | Base 50%, Media 20%, Trade 25%, Interaction 5% |
| Pharma | Scripts/Rx | Copay cards, HCP detailing, DTC | Base 70%, Media 10%, Trade 15%, Interaction 5% |
| Financial | Applications | Rates, branches, partner channels | Base 55%, Media 25%, Trade 15%, Interaction 5% |
| Tech/SaaS | Subscriptions | Trials, partner channels, pricing | Base 30%, Media 40%, Trade 20%, Interaction 10% |
| Telco | New subs | Plan pricing, device subsidy, churn | Base 50%, Media 20%, Trade 25%, Interaction 5% |

## Funnel Decomposition (Store Visits + Digital Sales)

When store visit or digital-to-store data is available, add a funnel layer:

```
Media Spend → Awareness (impressions/reach)
                 ↓
             Consideration (search, site visits)
                 ↓
             ┌───┴───┐
         Store Visit  Digital Visit
             ↓            ↓
         In-Store     Online
         Purchase     Purchase
             ↑            ↑
        Trade Marketing   Digital Trade
        (shelf, promo)    (coupons, delivery promos)
```

This doesn't require a separate model — it's a post-hoc allocation using observed funnel ratios:

```python
# Media-attributable store visits
media_driven_visits = total_visits * (media_contribution_share)
trade_driven_visits = total_visits * (trade_contribution_share)
organic_visits = total_visits * (baseline_share)

# Per-visit conversion rate
visit_to_purchase_rate = total_purchases / total_visits

# Final attribution
media_driven_sales = media_driven_visits * visit_to_purchase_rate * avg_ticket
trade_driven_sales = trade_driven_visits * visit_to_purchase_rate * avg_ticket
```

## The Holdco Exposure Play

When presenting to a CMO whose agency runs the MMM:

1. **Show the decomposition gap**: "Your agency's MMM shows 40% media contribution. Our analysis shows 20% media, 22% trade, 58% baseline."
2. **Quantify the overattribution**: "This means ~$X million of your media budget is being justified by sales that would have happened anyway."
3. **Show the interaction**: "Media and trade work together — cutting trade by 20% would reduce media ROI by 15% because in-store presence amplifies ad recall."
4. **Recommend rebalancing**: "Shifting $Y from underperforming media channels to trade co-op programs would increase total sales by Z%."

---
See also: `context_layer.md`, `acid_test_validation.md`, `scenario_planning.md`
