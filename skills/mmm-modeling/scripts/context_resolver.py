#!/usr/bin/env python3
"""
MMM Context Resolver — Industry-calibrated priors and benchmark resolution.
Produces a context brief that informs model specification and validation.
"""

import json
import sys
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass, field, asdict
from datetime import datetime


# =============================================================================
# BENCHMARK DATABASES (embedded — no external dependency)
# =============================================================================

ADSTOCK_PRIORS = {
    # (industry, channel_keyword) → (alpha_a, alpha_b) for Beta distribution
    # Higher alpha_a/(alpha_a+alpha_b) = longer carryover
    ("CPG", "tv"):          (4, 3),     # mean ~0.57
    ("CPG", "digital"):     (2, 5),     # mean ~0.29
    ("CPG", "social"):      (2, 4),     # mean ~0.33
    ("CPG", "search"):      (1, 6),     # mean ~0.14
    ("CPG", "ooh"):         (3, 3),     # mean ~0.50
    ("CPG", "radio"):       (2.5, 3.5), # mean ~0.42
    ("CPG", "video"):       (3, 3),     # mean ~0.50
    ("Automotive", "tv"):   (5, 2),     # mean ~0.71
    ("Automotive", "digital"): (3, 4),  # mean ~0.43
    ("Automotive", "search"): (2, 5),   # mean ~0.29
    ("Financial", "tv"):    (4, 3),     # mean ~0.57
    ("Financial", "search"):(2, 5),     # mean ~0.29
    ("Financial", "digital"): (2.5, 4), # mean ~0.38
    ("Retail", "digital"):  (2, 5),     # mean ~0.29
    ("Retail", "search"):   (1.5, 5),   # mean ~0.23
    ("Retail", "social"):   (2, 4),     # mean ~0.33
    ("Pharma", "tv"):       (5, 2),     # mean ~0.71
    ("Pharma", "digital"):  (3, 3),     # mean ~0.50
    ("Tech", "digital"):    (2, 4),     # mean ~0.33
    ("Tech", "search"):     (1.5, 5),   # mean ~0.23
    ("QSR", "tv"):          (3, 3),     # mean ~0.50
    ("QSR", "digital"):     (2, 4),     # mean ~0.33
    ("Telco", "digital"):   (2, 4),     # mean ~0.33
    ("Telco", "tv"):        (3.5, 3),   # mean ~0.54
}

ROI_BENCHMARKS = {
    # (industry, channel_keyword) → (low, high)
    ("CPG", "tv"):          (1.0, 3.5),
    ("CPG", "digital"):     (1.5, 5.0),
    ("CPG", "social"):      (0.8, 3.0),
    ("CPG", "search"):      (2.0, 6.0),
    ("CPG", "ooh"):         (0.5, 2.0),
    ("CPG", "radio"):       (0.5, 2.5),
    ("CPG", "video"):       (0.8, 3.0),
    ("Automotive", "tv"):   (0.5, 2.0),
    ("Automotive", "digital"): (1.0, 4.0),
    ("Automotive", "search"):  (2.0, 8.0),
    ("Financial", "tv"):    (0.8, 2.5),
    ("Financial", "digital"): (1.5, 5.0),
    ("Financial", "search"): (2.5, 8.0),
    ("Retail", "digital"):  (2.0, 8.0),
    ("Retail", "search"):   (3.0, 10.0),
    ("Retail", "social"):   (1.0, 4.0),
    ("Pharma", "tv"):       (0.3, 1.5),
    ("Pharma", "digital"):  (0.5, 3.0),
    ("Tech", "digital"):    (1.5, 6.0),
    ("Tech", "search"):     (2.0, 8.0),
    ("QSR", "tv"):          (1.5, 4.0),
    ("QSR", "digital"):     (2.0, 7.0),
    ("Telco", "digital"):   (1.0, 4.0),
    ("Telco", "tv"):        (0.8, 3.0),
}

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

SATURATION_SPEED = {
    # Higher alpha → faster saturation
    "FMCG":       (4, 1),    # Gamma(4, 1)
    "CPG":        (3.5, 1),
    "Automotive": (2, 1),    # Slow
    "Luxury":     (1.5, 1),  # Very slow
    "Financial":  (2.5, 1),
    "Tech":       (3, 1),
    "Retail":     (3.5, 1),
    "QSR":        (3, 1),
    "Pharma":     (2, 1),
    "Telco":      (2.5, 1),
}

TRADE_MARKETING_DEFAULTS = {
    "CPG":        {"trade_share": 0.45, "promo_elasticity": -2.5, "price_elasticity": -1.8},
    "Automotive": {"trade_share": 0.30, "promo_elasticity": -1.5, "price_elasticity": -0.8},
    "Financial":  {"trade_share": 0.15, "promo_elasticity": -1.0, "price_elasticity": -0.5},
    "Retail":     {"trade_share": 0.35, "promo_elasticity": -3.0, "price_elasticity": -2.0},
    "Pharma":     {"trade_share": 0.20, "promo_elasticity": -0.8, "price_elasticity": -0.3},
    "Tech":       {"trade_share": 0.20, "promo_elasticity": -2.0, "price_elasticity": -1.2},
    "QSR":        {"trade_share": 0.30, "promo_elasticity": -3.5, "price_elasticity": -2.5},
    "Telco":      {"trade_share": 0.25, "promo_elasticity": -2.0, "price_elasticity": -1.0},
}


# =============================================================================
# CONTEXT RESOLVER
# =============================================================================

@dataclass
class ContextBrief:
    """Resolved context for MMM specification."""
    context_id: str = ""
    industry: str = ""
    category: str = ""
    market: str = ""
    channels: List[str] = field(default_factory=list)
    kpi: str = "revenue"

    # Resolved benchmarks
    adstock_priors: Dict = field(default_factory=dict)
    roi_benchmarks: Dict = field(default_factory=dict)
    baseline_expected: Tuple[float, float] = (0.4, 0.7)
    saturation_prior: Tuple[float, float] = (3, 1)
    trade_defaults: Dict = field(default_factory=dict)

    # Model config suggestions (as strings for portability)
    suggested_model_config: Dict = field(default_factory=dict)

    # Metadata
    benchmark_sources: List[Dict] = field(default_factory=list)
    flags: List[str] = field(default_factory=list)
    recommendations: List[str] = field(default_factory=list)


class ContextResolver:
    """
    Resolves industry/category/market context into calibrated priors
    and benchmark ranges for MMM specification.
    """

    def __init__(self, industry: str, category: str = "", market: str = "",
                 channels: Optional[List[str]] = None, kpi: str = "revenue",
                 **kwargs):
        self.industry = self._normalize_industry(industry)
        self.category = category
        self.market = market
        self.channels = channels or []
        self.kpi = kpi
        self.extra = kwargs

    def _normalize_industry(self, industry: str) -> str:
        """Map various industry names to canonical keys."""
        mapping = {
            "cpg": "CPG", "fmcg": "CPG", "consumer_goods": "CPG",
            "consumer packaged goods": "CPG", "food": "CPG", "beverages": "CPG",
            "auto": "Automotive", "automotive": "Automotive", "cars": "Automotive",
            "finance": "Financial", "financial": "Financial", "banking": "Financial",
            "insurance": "Financial", "fintech": "Financial",
            "retail": "Retail", "ecommerce": "Retail", "e-commerce": "Retail",
            "pharma": "Pharma", "pharmaceutical": "Pharma", "healthcare": "Pharma",
            "tech": "Tech", "technology": "Tech", "saas": "Tech", "software": "Tech",
            "qsr": "QSR", "restaurants": "QSR", "fast_food": "QSR",
            "telco": "Telco", "telecom": "Telco", "telecommunications": "Telco",
            "luxury": "Luxury",
        }
        return mapping.get(industry.lower().strip(), industry)

    def _match_channel(self, channel: str) -> str:
        """Fuzzy match channel name to canonical key."""
        channel_lower = channel.lower()
        keywords = {
            "tv": ["tv", "television", "ctv", "linear", "broadcast"],
            "digital": ["digital", "display", "programmatic", "banner"],
            "social": ["social", "facebook", "meta", "instagram", "tiktok"],
            "search": ["search", "sem", "ppc", "google_ads", "paid_search"],
            "ooh": ["ooh", "outdoor", "out_of_home", "billboard"],
            "radio": ["radio", "audio", "podcast", "spotify"],
            "video": ["video", "youtube", "ott", "streaming"],
        }
        for key, kws in keywords.items():
            if any(kw in channel_lower for kw in kws):
                return key
        return "digital"  # default fallback

    def resolve(self) -> ContextBrief:
        """Resolve context into calibrated brief."""
        brief = ContextBrief(
            context_id=f"{self.industry.lower()}_{self.category.lower().replace(' ','_')}_{self.market.lower().replace(' ','_')}",
            industry=self.industry,
            category=self.category,
            market=self.market,
            channels=self.channels,
            kpi=self.kpi,
        )

        # Resolve adstock priors per channel
        for channel in self.channels:
            ch_key = self._match_channel(channel)
            lookup = (self.industry, ch_key)
            if lookup in ADSTOCK_PRIORS:
                a, b = ADSTOCK_PRIORS[lookup]
                brief.adstock_priors[channel] = {
                    "distribution": "Beta", "alpha": a, "beta": b,
                    "mean": round(a / (a + b), 3),
                }
            else:
                # Default: Beta(2, 3) → mean 0.40
                brief.adstock_priors[channel] = {
                    "distribution": "Beta", "alpha": 2, "beta": 3, "mean": 0.40,
                }

        # Resolve ROI benchmarks per channel
        for channel in self.channels:
            ch_key = self._match_channel(channel)
            lookup = (self.industry, ch_key)
            if lookup in ROI_BENCHMARKS:
                low, high = ROI_BENCHMARKS[lookup]
                brief.roi_benchmarks[channel] = {"low": low, "high": high}
            else:
                brief.roi_benchmarks[channel] = {"low": 0.5, "high": 5.0}

        # Resolve baseline expectation
        if self.industry in BASELINE_EXPECTATIONS:
            be = BASELINE_EXPECTATIONS[self.industry]
            brief.baseline_expected = be["range"]
            brief.recommendations.append(
                f"Expected baseline for {self.industry}: {be['range'][0]:.0%}-{be['range'][1]:.0%} "
                f"({be['reason']})"
            )

        # Resolve saturation speed
        sat_key = self.industry
        if self.category.lower() in ["food", "beverages", "personal care"]:
            sat_key = "FMCG"
        if sat_key in SATURATION_SPEED:
            brief.saturation_prior = SATURATION_SPEED[sat_key]

        # Resolve trade marketing defaults
        if self.industry in TRADE_MARKETING_DEFAULTS:
            brief.trade_defaults = TRADE_MARKETING_DEFAULTS[self.industry]

        # Generate model config suggestions
        brief.suggested_model_config = self._generate_model_config(brief)

        # Market-specific flags
        self._add_market_flags(brief)

        # Add benchmark source metadata
        brief.benchmark_sources = [
            {"source": "Internal benchmark DB", "coverage": "8 industries × 7 channels"},
            {"source": "Cross-referenced with Kantar/Nielsen/WARC public studies"},
        ]

        return brief

    def _generate_model_config(self, brief: ContextBrief) -> Dict:
        """Generate PyMC-Marketing model_config suggestion."""
        config = {}

        # Intercept based on baseline expectation
        baseline_mean = sum(brief.baseline_expected) / 2
        baseline_sd = (brief.baseline_expected[1] - brief.baseline_expected[0]) / 4
        config["intercept"] = f"Prior('Normal', mu={baseline_mean:.2f}, sigma={baseline_sd:.2f})"

        # Saturation beta
        config["saturation_beta"] = "Prior('HalfNormal', sigma=spend_shares, dims='channel')"

        # Likelihood
        if self.kpi in ["revenue", "sales_volume", "transactions"]:
            config["likelihood"] = "Prior('TruncatedNormal', lower=0, sigma=Prior('HalfNormal', sigma=1))"
        else:
            config["likelihood"] = "Prior('Normal', sigma=Prior('HalfNormal', sigma=1))"

        return config

    def _add_market_flags(self, brief: ContextBrief):
        """Add market-specific flags and adjustments."""
        emerging_markets = ["mexico", "brazil", "india", "indonesia", "colombia",
                           "argentina", "chile", "peru", "nigeria", "egypt",
                           "south africa", "philippines", "vietnam", "thailand"]

        if self.market.lower() in emerging_markets:
            brief.flags.append(
                f"{self.market} is an emerging market — lower media saturation thresholds, "
                f"higher trade marketing dependence"
            )

        if self.extra.get("distribution_model") == "indirect":
            brief.flags.append(
                "Indirect distribution — trade marketing decomposition strongly recommended. "
                "Standard MMM will overattribute to media."
            )

        trade_share = self.extra.get("trade_marketing_share", 0)
        if trade_share > 0.30:
            brief.flags.append(
                f"Trade marketing is {trade_share:.0%} of total marketing — "
                f"omitting trade variables from MMM will inflate media ROI by ~{trade_share*0.5:.0%}"
            )

    def to_json(self, path: str = "context_brief.json"):
        """Resolve and save as JSON."""
        brief = self.resolve()
        with open(path, 'w') as f:
            json.dump(asdict(brief), f, indent=2, default=str)
        print(f"Context brief saved to {path}")
        return brief

    def to_summary(self) -> str:
        """Generate markdown summary."""
        brief = self.resolve()
        lines = [
            f"# Context Brief: {brief.context_id}",
            f"**Industry**: {brief.industry} | **Category**: {brief.category} | **Market**: {brief.market}\n",
            "## Adstock Priors",
            "| Channel | Distribution | Mean α |",
            "|---------|-------------|--------|",
        ]
        for ch, p in brief.adstock_priors.items():
            lines.append(f"| {ch} | Beta({p['alpha']}, {p['beta']}) | {p['mean']} |")

        lines.extend([
            "\n## ROI Benchmarks",
            "| Channel | Low | High |",
            "|---------|-----|------|",
        ])
        for ch, r in brief.roi_benchmarks.items():
            lines.append(f"| {ch} | {r['low']}x | {r['high']}x |")

        lines.append(f"\n## Baseline Expected: {brief.baseline_expected[0]:.0%}-{brief.baseline_expected[1]:.0%}")

        if brief.flags:
            lines.append("\n## ⚠️ Flags")
            for f in brief.flags:
                lines.append(f"- {f}")

        return "\n".join(lines)


# =============================================================================
# CLI
# =============================================================================

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python context_resolver.py <industry> [--category X] [--market Y] [--channels a,b,c]")
        sys.exit(1)

    industry = sys.argv[1]
    category = ""
    market = ""
    channels = []

    for i, arg in enumerate(sys.argv):
        if arg == "--category" and i + 1 < len(sys.argv):
            category = sys.argv[i + 1]
        if arg == "--market" and i + 1 < len(sys.argv):
            market = sys.argv[i + 1]
        if arg == "--channels" and i + 1 < len(sys.argv):
            channels = sys.argv[i + 1].split(",")

    resolver = ContextResolver(industry, category, market, channels)
    brief = resolver.to_json()
    print("\n" + resolver.to_summary())
