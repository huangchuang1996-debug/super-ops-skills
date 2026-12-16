# Context Layer (Industry-Calibrated Priors)

The context layer resolves industry, category, market, and SKU-level benchmarks *before* model specification, so the MMM encodes domain knowledge rather than relying on flat priors.

This is how you break the holdco "proprietary benchmarks" moat — all the data is publicly available; the value is in the systematic resolution and encoding.

## Architecture

```
Client Brief (industry, category, market, channels)
  ↓
┌─────────────────────────────────────────────────────┐
│ CONTEXT RESOLVER                                     │
│                                                      │
│  1. Industry Classification (GICS/NAICS)            │
│  2. Web Search: benchmarks for {industry} × {market}│
│  3. Channel Benchmark Resolution                     │
│  4. Prior Calibration (map benchmarks → priors)     │
│  5. Baseline Expectation Setting                     │
│                                                      │
│  → Produces: context_brief.json                      │
│  → Produces: calibrated_priors.py (model_config)    │
└─────────────────────────────────────────────────────┘
  ↓
MMM Specification (priors informed by context)
```

## Context Schema

The context layer expects a structured brief:

```python
context = {
    "client": "Acme Corp",
    "industry": "CPG",                    # CPG, Automotive, Financial, Retail, Pharma, Tech, Telco, QSR
    "category": "Beverages",              # Category within industry
    "subcategory": "Carbonated Soft Drinks",  # Optional
    "market": "Mexico",                   # Country or region
    "market_tier": "emerging",            # developed, emerging
    "channels": ["tv", "digital_display", "social", "search", "ooh"],
    "kpi": "sales_volume",               # revenue, sales_volume, leads, app_installs, store_visits
    "currency": "MXN",
    "annual_media_budget": 50_000_000,
    "distribution_model": "indirect",     # direct, indirect, hybrid
    "trade_marketing_share": 0.45,        # % of total marketing in trade
    "seasonality_pattern": "holiday_heavy", # flat, holiday_heavy, back_to_school, weather_driven
    "competitive_intensity": "high",      # low, medium, high
    "brand_maturity": "established",      # launch, growth, established, decline
}
```

## Benchmark Sources (Web-Searchable)

The LLM should search for current data from these sources:

| Source | What It Provides | Search Pattern |
|--------|-----------------|----------------|
| **Kantar / Worldpanel** | Category benchmarks, media ROI by industry | `"Kantar" "{industry}" "{market}" media ROI {year}` |
| **Nielsen** | FMCG category benchmarks, retail data | `"Nielsen" "{category}" "{market}" marketing effectiveness` |
| **WARC** | Media effectiveness studies, Multiplier Effect | `"WARC" "{industry}" ROI benchmark {year}` |
| **eMarketer / Insider Intelligence** | Digital channel benchmarks, CPM/CPC | `"eMarketer" "{channel}" benchmark "{market}" {year}` |
| **Meta/Google benchmarks** | Platform-specific CPM, CTR, CVR by industry | `"Meta" "{industry}" advertising benchmark {year}` |
| **IPA Databank** | Long-term effectiveness, brand vs performance | `"IPA" effectiveness "{industry}" share of voice` |
| **Statista** | Ad spend by market, industry splits | `"Statista" advertising spend "{market}" "{industry}"` |
| **Triple Whale** | DTC/ecommerce benchmarks | `"Triple Whale" benchmark "{category}" ROAS` |

## Prior Calibration Rules

### Adstock Priors by Channel × Industry

```python
ADSTOCK_PRIORS = {
    # (industry, channel) → (alpha_mean, alpha_concentration)
    # Higher alpha = longer carryover
    ("CPG", "tv"):          {"alpha": Prior("Beta", alpha=4, beta=3)},      # ~0.57, long
    ("CPG", "digital"):     {"alpha": Prior("Beta", alpha=2, beta=5)},      # ~0.29, short
    ("CPG", "social"):      {"alpha": Prior("Beta", alpha=2, beta=4)},      # ~0.33
    ("CPG", "search"):      {"alpha": Prior("Beta", alpha=1, beta=6)},      # ~0.14, very short
    ("CPG", "ooh"):         {"alpha": Prior("Beta", alpha=3, beta=3)},      # ~0.50
    ("Automotive", "tv"):   {"alpha": Prior("Beta", alpha=5, beta=2)},      # ~0.71, very long
    ("Automotive", "digital"): {"alpha": Prior("Beta", alpha=3, beta=4)},   # ~0.43
    ("Financial", "tv"):    {"alpha": Prior("Beta", alpha=4, beta=3)},      # ~0.57
    ("Financial", "search"):{"alpha": Prior("Beta", alpha=2, beta=5)},      # ~0.29
    ("Retail", "digital"):  {"alpha": Prior("Beta", alpha=2, beta=5)},      # ~0.29
    ("Pharma", "tv"):       {"alpha": Prior("Beta", alpha=5, beta=2)},      # ~0.71, very long
    ("Tech", "digital"):    {"alpha": Prior("Beta", alpha=2, beta=4)},      # ~0.33
    ("QSR", "tv"):          {"alpha": Prior("Beta", alpha=3, beta=3)},      # ~0.50
    ("Telco", "digital"):   {"alpha": Prior("Beta", alpha=2, beta=4)},      # ~0.33
}
```

### ROI Benchmark Ranges by Industry × Channel

```python
ROI_BENCHMARKS = {
    ("CPG", "tv"):          (1.0, 3.5),
    ("CPG", "digital"):     (1.5, 5.0),
    ("CPG", "social"):      (0.8, 3.0),
    ("CPG", "search"):      (2.0, 6.0),
    ("CPG", "ooh"):         (0.5, 2.0),
    ("Automotive", "tv"):   (0.5, 2.0),
    ("Automotive", "digital"): (1.0, 4.0),
    ("Automotive", "search"):  (2.0, 8.0),
    ("Financial", "tv"):    (0.8, 2.5),
    ("Financial", "digital"): (1.5, 5.0),
    ("Retail", "digital"):  (2.0, 8.0),
    ("Retail", "search"):   (3.0, 10.0),
    ("Pharma", "tv"):       (0.3, 1.5),
    ("Tech", "digital"):    (1.5, 6.0),
    ("QSR", "tv"):          (1.5, 4.0),
    ("QSR", "digital"):     (2.0, 7.0),
    ("Telco", "digital"):   (1.0, 4.0),
}
```

### Baseline Expectations by Industry

```python
BASELINE_EXPECTATIONS = {
    "CPG":        {"range": (0.55, 0.80), "reason": "Strong brand equity, repeat purchase"},
    "Automotive": {"range": (0.30, 0.55), "reason": "Considered purchase, media-influenced"},
    "Financial":  {"range": (0.50, 0.75), "reason": "Regulated, trust-driven"},
    "Retail":     {"range": (0.40, 0.65), "reason": "Mix of brand and promotion-driven"},
    "Pharma":     {"range": (0.60, 0.85), "reason": "Prescription-driven, long cycles"},
    "Tech":       {"range": (0.25, 0.50), "reason": "Performance-driven, short cycles"},
    "QSR":        {"range": (0.45, 0.65), "reason": "Habitual + promotional"},
    "Telco":      {"range": (0.50, 0.70), "reason": "Subscription-based, churn-driven"},
}
```

### Saturation Speed by Category

```python
SATURATION_SPEED = {
    # How quickly channels saturate (lam prior for LogisticSaturation)
    "FMCG_food":        Prior("Gamma", alpha=4, beta=1),    # Fast saturation
    "FMCG_beverages":   Prior("Gamma", alpha=3.5, beta=1),
    "FMCG_personal":    Prior("Gamma", alpha=3, beta=1),
    "Automotive":       Prior("Gamma", alpha=2, beta=1),     # Slow saturation
    "Luxury":           Prior("Gamma", alpha=1.5, beta=1),   # Very slow
    "Financial":        Prior("Gamma", alpha=2.5, beta=1),
    "Tech_SaaS":        Prior("Gamma", alpha=3, beta=1),
    "Retail_ecommerce": Prior("Gamma", alpha=3.5, beta=1),  # Fast
    "QSR":              Prior("Gamma", alpha=3, beta=1),
}
```

## Context Brief Output

The resolver produces a structured brief:

```json
{
  "context_id": "acme_beverages_mexico_2026",
  "industry": "CPG",
  "category": "Beverages",
  "market": "Mexico",
  "resolved_benchmarks": {
    "tv_roi_range": [1.0, 3.5],
    "social_roi_range": [0.8, 3.0],
    "baseline_expected": [0.55, 0.80],
    "adstock_tv_alpha_mean": 0.57
  },
  "calibrated_model_config": {
    "intercept": "Prior('Normal', mu=0.65, sigma=0.10)",
    "saturation_beta": "Prior('HalfNormal', sigma=spend_shares, dims='channel')"
  },
  "benchmark_sources": [
    {"source": "Kantar", "metric": "CPG TV ROI", "value": "2.1x", "year": 2025},
    {"source": "Nielsen", "metric": "Beverages baseline", "value": "68%", "year": 2025}
  ],
  "flags": [
    "Mexico is an emerging market — adjust for lower media saturation thresholds",
    "Indirect distribution — trade marketing decomposition recommended"
  ]
}
```

## How the LLM Uses Context

1. **Before model specification**: Read context_brief.json → set informative priors
2. **During diagnostics**: Compare MMM ROI against resolved benchmarks
3. **In acid-test**: Use baseline expectations for absorption check
4. **In reporting**: Include benchmark comparisons in executive output
5. **In scenario planning**: Use industry saturation curves for budget sweep interpretation

## Adaptive Resolution

The context layer adapts depth based on available information:

| Available Context | Resolution Depth | Prior Informativeness |
|-------------------|-----------------|----------------------|
| Industry only | Category-level defaults | Moderately informative |
| Industry + category | Subcategory benchmarks | Informative |
| Industry + category + market | Market-adjusted benchmarks | Highly informative |
| Full brief + historical data | Empirical Bayes from past models | Maximally informative |

---
See also: `acid_test_validation.md`, `model_specification.md`, `diagnostics_benchmarks.md`
