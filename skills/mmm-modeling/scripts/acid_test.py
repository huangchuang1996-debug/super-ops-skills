#!/usr/bin/env python3
"""
MMM Acid-Test Validation — Model Integrity Report
Runs pre-model and post-model tests to verify MMM results are trustworthy.
Produces JSON + HTML + summary for executive reporting.
"""

import pandas as pd
import numpy as np
import json
import sys
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass, field, asdict
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')


@dataclass
class TestResult:
    """Single test result."""
    name: str
    status: str          # "pass", "warn", "fail"
    score: float         # 0-1
    value: float         # raw metric value
    threshold: float     # comparison threshold
    detail: str          # human-readable explanation
    weight: float = 0.1  # weight in composite score
    channel: str = ""    # channel-specific (if applicable)


@dataclass
class IntegrityReport:
    """Complete integrity report."""
    timestamp: str = ""
    tests: List[TestResult] = field(default_factory=list)
    composite_score: float = 0.0
    rating: str = ""
    flags: List[str] = field(default_factory=list)
    recommendations: List[str] = field(default_factory=list)


class AcidTestValidator:
    """
    Runs acid-test battery on MMM data and results.

    Pre-model tests: Run with raw data before fitting.
    Post-model tests: Run with fitted model results.
    """

    def __init__(self, df: pd.DataFrame, date_col: str, kpi_col: str,
                 media_cols: List[str], control_cols: Optional[List[str]] = None):
        self.df = df.copy()
        self.date_col = date_col
        self.kpi_col = kpi_col
        self.media_cols = media_cols
        self.control_cols = control_cols or []
        self.y = df[kpi_col].values.astype(float)
        self.report = IntegrityReport(timestamp=datetime.now().isoformat())

    # =========================================================================
    # PRE-MODEL TESTS
    # =========================================================================

    def run_pre_model_tests(self) -> IntegrityReport:
        """Run all pre-model integrity checks."""
        print("=" * 60)
        print("ACID-TEST: PRE-MODEL INTEGRITY CHECKS")
        print("=" * 60)

        self._test_baseline_forecast()
        self._test_granger_causality()
        self._test_vif_multicollinearity()
        self._test_stationarity()
        self._test_spend_concentration()

        self._compute_composite_score()
        return self.report

    def _test_baseline_forecast(self):
        """Test 1: Holt-Winters baseline forecast without media."""
        print("\n[1/5] Baseline Forecast (Holt-Winters)...")

        try:
            from statsmodels.tsa.holtwinters import ExponentialSmoothing

            # Determine seasonal period
            n = len(self.y)
            seasonal_periods = min(52, n // 3)  # need at least 3 full cycles

            if seasonal_periods < 4:
                self.report.tests.append(TestResult(
                    name="baseline_forecast", status="warn", score=0.5,
                    value=0, threshold=0.85,
                    detail=f"Insufficient data for seasonal ETS ({n} observations)",
                    weight=0.20
                ))
                return

            model = ExponentialSmoothing(
                self.y, trend="add", seasonal="add",
                seasonal_periods=seasonal_periods
            ).fit(optimized=True)

            ets_pred = model.fittedvalues
            ss_res = np.sum((self.y - ets_pred) ** 2)
            ss_tot = np.sum((self.y - self.y.mean()) ** 2)
            ets_r2 = 1 - ss_res / ss_tot if ss_tot > 0 else 0

            if ets_r2 > 0.85:
                status, score = "fail", 0.2
                detail = (f"ETS R²={ets_r2:.3f} — baseline explains {ets_r2*100:.0f}% of variance. "
                         f"Media attribution will be fragile.")
            elif ets_r2 > 0.60:
                status, score = "warn", 0.6
                detail = (f"ETS R²={ets_r2:.3f} — moderate baseline. "
                         f"Media may add value but interpret with caution.")
            else:
                status, score = "pass", 1.0
                detail = (f"ETS R²={ets_r2:.3f} — significant unexplained variance. "
                         f"Media variables likely contribute meaningful signal.")

            self.report.tests.append(TestResult(
                name="baseline_forecast", status=status, score=score,
                value=round(ets_r2, 4), threshold=0.85,
                detail=detail, weight=0.20
            ))

        except ImportError:
            self.report.tests.append(TestResult(
                name="baseline_forecast", status="warn", score=0.5,
                value=0, threshold=0.85,
                detail="statsmodels not available — skipping ETS test",
                weight=0.20
            ))

    def _test_granger_causality(self):
        """Test 2: Granger causality per channel."""
        print("[2/5] Granger Causality...")

        try:
            from statsmodels.tsa.stattools import grangercausalitytests

            pass_count = 0
            total = len(self.media_cols)

            for channel in self.media_cols:
                test_data = np.column_stack([self.y, self.df[channel].values])
                try:
                    result = grangercausalitytests(test_data, maxlag=4, verbose=False)
                    # Get minimum p-value across lags
                    min_p = min(result[lag][0]['ssr_ftest'][1] for lag in result)
                    granger_pass = min_p < 0.05

                    if granger_pass:
                        pass_count += 1

                    self.report.tests.append(TestResult(
                        name=f"granger_{channel}", status="pass" if granger_pass else "warn",
                        score=1.0 if granger_pass else 0.3,
                        value=round(min_p, 4), threshold=0.05,
                        detail=f"{'Granger-causal' if granger_pass else 'No causal evidence'} (p={min_p:.4f})",
                        weight=0.15 / total, channel=channel
                    ))
                except Exception:
                    pass_count += 0.5  # neutral
                    self.report.tests.append(TestResult(
                        name=f"granger_{channel}", status="warn", score=0.5,
                        value=0, threshold=0.05,
                        detail=f"Granger test failed for {channel} (insufficient variation?)",
                        weight=0.15 / total, channel=channel
                    ))

            pass_rate = pass_count / total if total > 0 else 0
            if pass_rate < 0.5:
                self.report.flags.append(
                    f"Only {pass_rate*100:.0f}% of channels show Granger causality — "
                    f"media may not precede KPI changes"
                )

        except ImportError:
            self.report.tests.append(TestResult(
                name="granger_causality", status="warn", score=0.5,
                value=0, threshold=0.05,
                detail="statsmodels not available — skipping Granger test",
                weight=0.15
            ))

    def _test_vif_multicollinearity(self):
        """Test 3: VIF multicollinearity."""
        print("[3/5] VIF Multicollinearity...")

        try:
            from statsmodels.stats.outliers_influence import variance_inflation_factor

            media_data = self.df[self.media_cols].dropna()
            # Add constant for VIF calculation
            media_data = media_data.assign(const=1)

            vif_results = {}
            max_vif = 0

            for i, col in enumerate(self.media_cols):
                try:
                    vif = variance_inflation_factor(media_data.values, i)
                    vif_results[col] = vif
                    max_vif = max(max_vif, vif)
                except Exception:
                    vif_results[col] = np.nan

            if max_vif > 10:
                status, score = "fail", 0.2
                detail = f"Max VIF={max_vif:.1f} — severe multicollinearity. MMM cannot separate these channels."
            elif max_vif > 5:
                status, score = "warn", 0.5
                detail = f"Max VIF={max_vif:.1f} — moderate multicollinearity. Channel attribution may be unstable."
            else:
                status, score = "pass", 1.0
                detail = f"Max VIF={max_vif:.1f} — channels are sufficiently independent."

            high_vif_channels = [ch for ch, v in vif_results.items() if v > 5]
            if high_vif_channels:
                self.report.flags.append(
                    f"High VIF channels: {', '.join(high_vif_channels)} — "
                    f"holdcos can shift attribution between these at will"
                )

            self.report.tests.append(TestResult(
                name="vif_multicollinearity", status=status, score=score,
                value=round(max_vif, 2), threshold=10.0,
                detail=detail, weight=0.15
            ))

        except ImportError:
            self.report.tests.append(TestResult(
                name="vif_multicollinearity", status="warn", score=0.5,
                value=0, threshold=10.0,
                detail="statsmodels not available — skipping VIF test",
                weight=0.15
            ))

    def _test_stationarity(self):
        """Test 4: ADF stationarity test."""
        print("[4/5] Stationarity (ADF)...")

        try:
            from statsmodels.tsa.stattools import adfuller

            result = adfuller(self.y, maxlag=12)
            adf_stat, p_value = result[0], result[1]

            if p_value < 0.05:
                status, score = "pass", 1.0
                detail = f"Stationary (ADF p={p_value:.4f}). Safe for MMM."
            else:
                status, score = "warn", 0.5
                detail = f"Non-stationary (ADF p={p_value:.4f}). Consider differencing or detrending."
                self.report.recommendations.append(
                    "KPI is non-stationary — add trend component or use first-differenced KPI"
                )

            self.report.tests.append(TestResult(
                name="stationarity_adf", status=status, score=score,
                value=round(p_value, 4), threshold=0.05,
                detail=detail, weight=0.10
            ))

        except ImportError:
            self.report.tests.append(TestResult(
                name="stationarity_adf", status="warn", score=0.5,
                value=0, threshold=0.05,
                detail="statsmodels not available", weight=0.10
            ))

    def _test_spend_concentration(self):
        """Test 5: Spend concentration (Herfindahl-like index)."""
        print("[5/5] Spend Concentration...")

        for channel in self.media_cols:
            x = self.df[channel].values.astype(float)
            x_pos = x[x > 0]

            if len(x_pos) == 0:
                self.report.tests.append(TestResult(
                    name=f"concentration_{channel}", status="fail", score=0.0,
                    value=1.0, threshold=0.10,
                    detail=f"{channel}: No positive spend — cannot estimate effect.",
                    weight=0.05 / len(self.media_cols), channel=channel
                ))
                continue

            shares = x_pos / x_pos.sum()
            hhi = (shares ** 2).sum()
            n = len(x_pos)
            # Normalized HHI: (HHI - 1/n) / (1 - 1/n)
            norm_hhi = (hhi - 1/n) / (1 - 1/n) if n > 1 else 1.0

            if norm_hhi > 0.15:
                status, score = "warn", 0.5
                detail = f"{channel}: Concentrated spend (HHI={norm_hhi:.3f}). Harder to identify."
            else:
                status, score = "pass", 1.0
                detail = f"{channel}: Well-distributed spend (HHI={norm_hhi:.3f})."

            self.report.tests.append(TestResult(
                name=f"concentration_{channel}", status=status, score=score,
                value=round(norm_hhi, 4), threshold=0.15,
                detail=detail, weight=0.05 / len(self.media_cols), channel=channel
            ))

    # =========================================================================
    # POST-MODEL TESTS
    # =========================================================================

    def run_post_model_tests(self, mmm_results: Dict) -> IntegrityReport:
        """
        Run post-model integrity checks.

        mmm_results should contain:
        - 'r2': float — model R²
        - 'channel_contributions': dict — {channel: contribution_value}
        - 'channel_roas': dict — {channel: roas_value}
        - 'baseline_pct': float — baseline as % of total predicted
        - 'total_predicted': np.array — predicted KPI values
        """
        print("\n" + "=" * 60)
        print("ACID-TEST: POST-MODEL INTEGRITY CHECKS")
        print("=" * 60)

        self._test_baseline_absorption(mmm_results)
        self._test_roi_plausibility(mmm_results)
        self._test_contribution_concentration(mmm_results)
        self._test_media_marginal_r2(mmm_results)

        self._compute_composite_score()
        return self.report

    def _test_baseline_absorption(self, results: Dict):
        """Test 7: Compare MMM baseline vs Holt-Winters baseline."""
        print("\n[Post-1] Baseline Absorption Check...")

        mmm_baseline = results.get('baseline_pct', 0.5)

        # Find ETS R² from pre-model tests
        ets_test = next((t for t in self.report.tests if t.name == "baseline_forecast"), None)
        ets_r2 = ets_test.value if ets_test else 0.65

        absorption_gap = ets_r2 - mmm_baseline

        if absorption_gap > 0.20:
            status, score = "fail", 0.1
            detail = (f"Absorption gap={absorption_gap:.0%}. MMM baseline={mmm_baseline:.0%} vs "
                     f"ETS baseline={ets_r2:.0%}. MMM is attributing {absorption_gap:.0%} of natural "
                     f"demand to media channels. THIS IS THE HOLDCO PLAY.")
            self.report.flags.append(
                f"CRITICAL: {absorption_gap:.0%} of baseline demand absorbed into media attribution"
            )
        elif absorption_gap > 0.10:
            status, score = "warn", 0.5
            detail = f"Moderate absorption gap={absorption_gap:.0%}. Interpret media ROI with caution."
        else:
            status, score = "pass", 1.0
            detail = f"Absorption gap={absorption_gap:.0%}. Baseline attribution is consistent."

        self.report.tests.append(TestResult(
            name="baseline_absorption", status=status, score=score,
            value=round(absorption_gap, 4), threshold=0.15,
            detail=detail, weight=0.20
        ))

    def _test_roi_plausibility(self, results: Dict, benchmarks: Optional[Dict] = None):
        """Test 9: ROI plausibility vs industry benchmarks."""
        print("[Post-2] ROI Plausibility...")

        if benchmarks is None:
            # Default benchmarks (override with context layer)
            benchmarks = {
                "tv": (0.5, 5.0), "radio": (0.3, 3.0),
                "digital": (1.0, 6.0), "social": (0.5, 4.0),
                "search": (1.5, 8.0), "display": (0.3, 3.0),
                "ooh": (0.3, 2.5), "video": (0.5, 4.0),
            }

        channel_roas = results.get('channel_roas', {})
        all_plausible = True

        for channel, roi in channel_roas.items():
            # Find matching benchmark (fuzzy match)
            bench_key = next((k for k in benchmarks if k in channel.lower()), None)
            if bench_key:
                low, high = benchmarks[bench_key]
                if roi > high * 2:
                    status = "fail"
                    detail = f"{channel} ROI={roi:.1f}x — implausibly high (benchmark: {low}-{high}x)"
                    all_plausible = False
                    self.report.flags.append(f"{channel} ROI={roi:.1f}x exceeds 2× industry maximum")
                elif roi < low * 0.5:
                    status = "warn"
                    detail = f"{channel} ROI={roi:.1f}x — unusually low (benchmark: {low}-{high}x)"
                else:
                    status = "pass"
                    detail = f"{channel} ROI={roi:.1f}x — within benchmark range ({low}-{high}x)"

                self.report.tests.append(TestResult(
                    name=f"roi_plausibility_{channel}", status=status,
                    score=1.0 if status == "pass" else (0.5 if status == "warn" else 0.1),
                    value=round(roi, 3), threshold=high,
                    detail=detail, weight=0.15 / max(len(channel_roas), 1),
                    channel=channel
                ))

    def _test_contribution_concentration(self, results: Dict):
        """Check if a single channel dominates contributions."""
        print("[Post-3] Contribution Concentration...")

        contributions = results.get('channel_contributions', {})
        if not contributions:
            return

        total = sum(contributions.values())
        if total == 0:
            return

        shares = {ch: v / total for ch, v in contributions.items()}
        max_share = max(shares.values())
        max_channel = max(shares, key=shares.get)

        if max_share > 0.50:
            status, score = "warn", 0.4
            detail = f"{max_channel} drives {max_share:.0%} of attributed contribution — suspicious concentration."
            self.report.flags.append(f"Single channel ({max_channel}) drives {max_share:.0%} of attribution")
        else:
            status, score = "pass", 1.0
            detail = f"Contributions well-distributed (max: {max_channel} at {max_share:.0%})."

        self.report.tests.append(TestResult(
            name="contribution_concentration", status=status, score=score,
            value=round(max_share, 4), threshold=0.50,
            detail=detail, weight=0.10
        ))

    def _test_media_marginal_r2(self, results: Dict):
        """Media marginal R² = MMM R² - ETS R²."""
        print("[Post-4] Media Marginal R²...")

        mmm_r2 = results.get('r2', 0)
        ets_test = next((t for t in self.report.tests if t.name == "baseline_forecast"), None)
        ets_r2 = ets_test.value if ets_test else 0

        marginal_r2 = mmm_r2 - ets_r2

        if marginal_r2 < 0.03:
            status, score = "fail", 0.1
            detail = f"Media marginal R²={marginal_r2:.3f} — media adds almost nothing beyond seasonality."
            self.report.flags.append("Media variables add <3% explanatory power beyond baseline")
        elif marginal_r2 < 0.08:
            status, score = "warn", 0.5
            detail = f"Media marginal R²={marginal_r2:.3f} — modest media contribution."
        else:
            status, score = "pass", 1.0
            detail = f"Media marginal R²={marginal_r2:.3f} — media meaningfully improves model."

        self.report.tests.append(TestResult(
            name="media_marginal_r2", status=status, score=score,
            value=round(marginal_r2, 4), threshold=0.05,
            detail=detail, weight=0.15
        ))

    # =========================================================================
    # COMPOSITE SCORING
    # =========================================================================

    def _compute_composite_score(self):
        """Compute weighted composite integrity score."""
        if not self.report.tests:
            return

        total_weight = sum(t.weight for t in self.report.tests)
        if total_weight == 0:
            return

        weighted_score = sum(t.score * t.weight for t in self.report.tests)
        self.report.composite_score = round(weighted_score / total_weight * 100, 1)

        if self.report.composite_score >= 85:
            self.report.rating = "HIGH_INTEGRITY"
        elif self.report.composite_score >= 70:
            self.report.rating = "MODERATE_INTEGRITY"
        else:
            self.report.rating = "LOW_INTEGRITY"

    # =========================================================================
    # OUTPUT
    # =========================================================================

    def to_json(self, path: str = "integrity_report.json"):
        """Save report as JSON."""
        report_dict = {
            "timestamp": self.report.timestamp,
            "composite_score": self.report.composite_score,
            "rating": self.report.rating,
            "flags": self.report.flags,
            "recommendations": self.report.recommendations,
            "tests": [asdict(t) for t in self.report.tests],
        }
        with open(path, 'w') as f:
            json.dump(report_dict, f, indent=2, default=str)
        print(f"\nReport saved to {path}")
        return report_dict

    def to_summary(self) -> str:
        """Generate markdown summary."""
        lines = [
            f"# Model Integrity Report",
            f"**Score: {self.report.composite_score:.0f}/100 — {self.report.rating}**",
            f"*Generated: {self.report.timestamp}*\n",
        ]

        if self.report.flags:
            lines.append("## ⚠️ Flags")
            for flag in self.report.flags:
                lines.append(f"- {flag}")
            lines.append("")

        lines.append("## Test Results")
        lines.append("| Test | Status | Value | Threshold | Detail |")
        lines.append("|------|--------|-------|-----------|--------|")
        for t in self.report.tests:
            icon = {"pass": "✅", "warn": "⚠️", "fail": "❌"}.get(t.status, "?")
            lines.append(f"| {t.name} | {icon} | {t.value} | {t.threshold} | {t.detail[:80]} |")

        if self.report.recommendations:
            lines.append("\n## Recommendations")
            for rec in self.report.recommendations:
                lines.append(f"- {rec}")

        return "\n".join(lines)


# =========================================================================
# CLI INTERFACE
# =========================================================================

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python acid_test.py <data.csv> [--kpi sales] [--media ch1,ch2,ch3]")
        sys.exit(1)

    csv_path = sys.argv[1]
    kpi_col = "sales"
    media_cols = None

    # Parse args
    for i, arg in enumerate(sys.argv):
        if arg == "--kpi" and i + 1 < len(sys.argv):
            kpi_col = sys.argv[i + 1]
        if arg == "--media" and i + 1 < len(sys.argv):
            media_cols = sys.argv[i + 1].split(",")

    df = pd.read_csv(csv_path)

    # Auto-detect media columns if not specified
    if media_cols is None:
        media_cols = [c for c in df.columns
                     if any(kw in c.lower() for kw in
                           ['spend', 'cost', 'media', 'ad_', 'ads_', 'impressions',
                            'tv', 'radio', 'social', 'search', 'display', 'digital'])]

    # Auto-detect date column
    date_col = next((c for c in df.columns
                    if any(kw in c.lower() for kw in ['date', 'week', 'period'])), None)

    if not date_col:
        print("ERROR: No date column found")
        sys.exit(1)

    print(f"KPI: {kpi_col}")
    print(f"Media: {media_cols}")
    print(f"Date: {date_col}")
    print(f"Observations: {len(df)}")

    validator = AcidTestValidator(df, date_col, kpi_col, media_cols)
    report = validator.run_pre_model_tests()

    print("\n" + validator.to_summary())
    validator.to_json("integrity_report.json")
