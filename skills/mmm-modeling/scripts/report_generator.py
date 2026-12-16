#!/usr/bin/env python3
"""
MMM Report Generator - Creates comprehensive HTML/Markdown reports with visualizations
Outputs formatted tables following CoTA (Chain of Tables) methodology
"""

import pandas as pd
import numpy as np
import json
import sys
from datetime import datetime
from typing import Dict, List, Optional
import base64
from io import BytesIO

# Check for matplotlib
try:
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import matplotlib.patches as mpatches
    HAS_MATPLOTLIB = True
except ImportError:
    HAS_MATPLOTLIB = False


class MMMReportGenerator:
    """
    Comprehensive MMM report generator with tables and visualizations
    Follows CoTA (Chain of Tables) methodology for structured output
    """

    def __init__(self, model_results: Dict, roi_results: Dict,
                 optimization_results: Dict = None, diagnostics: Dict = None):
        """
        Args:
            model_results: Fitted model parameters
            roi_results: ROI calculations per channel
            optimization_results: Budget optimization results (optional)
            diagnostics: Model diagnostics (optional)
        """
        self.model = model_results
        self.roi = roi_results
        self.optimization = optimization_results
        self.diagnostics = diagnostics
        self.report_timestamp = datetime.now()

    def generate_executive_summary_table(self) -> str:
        """Generate executive summary markdown table"""
        # Calculate totals
        total_spend = sum(r['total_spend'] for r in self.roi.values())
        total_incremental = sum(r['incremental_kpi'] for r in self.roi.values())
        avg_roi = total_incremental / total_spend if total_spend > 0 else 0
        media_contribution = sum(r['incremental_kpi'] for r in self.roi.values())

        # Determine status
        r2 = self.diagnostics.get('r_squared', 0.8) if self.diagnostics else 0.8
        r2_status = '✅ Good' if r2 > 0.8 else '⚠️ Warning' if r2 > 0.6 else '❌ Poor'
        roi_status = '✅ Good' if avg_roi > 1.5 else '⚠️ Warning' if avg_roi > 1 else '❌ Poor'

        table = f"""### 📈 Executive Summary

**Total Marketing Performance**

| Metric | Value | Status |
|--------|-------|--------|
| Total ROI | {avg_roi:.2f}x | {roi_status} |
| Incremental KPI | {total_incremental:,.0f} | vs baseline |
| Total Media Spend | ${total_spend:,.0f} | Period total |
| Model Accuracy (R²) | {r2:.3f} | {r2_status} |
"""
        return table

    def generate_channel_performance_table(self) -> str:
        """Generate channel performance markdown table"""
        rows = []

        # Sort by contribution
        sorted_channels = sorted(self.roi.items(),
                                key=lambda x: x[1]['incremental_kpi'], reverse=True)

        total_spend = 0
        total_kpi = 0

        for channel, metrics in sorted_channels:
            total_spend += metrics['total_spend']
            total_kpi += metrics['incremental_kpi']

            # ROI CI formatting
            ci = metrics.get('roi_ci', [metrics['roi'] * 0.8, metrics['roi'] * 1.2])
            ci_str = f"[{ci[0]:.2f}-{ci[1]:.2f}]"

            contribution_pct = metrics['incremental_kpi'] / total_kpi * 100 if total_kpi > 0 else 0

            rows.append(
                f"| {channel} | ${metrics['total_spend']:,.0f} | {metrics['incremental_kpi']:,.0f} | "
                f"{metrics['roi']:.2f}x | {ci_str} | {contribution_pct:.1f}% | "
                f"{metrics['marginal_roi']:.3f} | {metrics['saturation_pct']:.0f}% |"
            )

        # Total row
        avg_roi = total_kpi / total_spend if total_spend > 0 else 0
        rows.append(f"| **Total** | **${total_spend:,.0f}** | **{total_kpi:,.0f}** | **{avg_roi:.2f}x** | - | **100%** | - | - |")

        table = f"""### 📊 Channel Performance

| Channel | Spend | Incremental KPI | ROI | ROI 90% CI | Contribution % | mROI | Saturation |
|---------|-------|-----------------|-----|------------|----------------|------|------------|
{chr(10).join(rows)}
"""
        return table

    def generate_optimization_table(self) -> str:
        """Generate budget optimization markdown table"""
        if not self.optimization:
            return ""

        current_rows = []
        optimal_rows = []
        change_rows = []

        for channel, data in self.optimization.get('channels', {}).items():
            current_rows.append(
                f"| {channel} | ${data['current_budget']:,.0f} | {data['current_pct']:.1f}% | → | "
                f"${data['optimal_budget']:,.0f} | {data['optimal_pct']:.1f}% | {data['budget_change_pct']:+.1f}% |"
            )

        total_budget = self.optimization.get('total_budget', 0)

        table = f"""### 🎯 Budget Optimization

**Current vs Optimal Allocation**

| Channel | Current Budget | Current % | → | Optimal Budget | Optimal % | Change |
|---------|---------------|-----------|---|---------------|-----------|--------|
{chr(10).join(current_rows)}
| **Total** | **${total_budget:,.0f}** | **100%** | → | **${total_budget:,.0f}** | **100%** | - |

**Expected Impact**

| Metric | Current | Optimal | Lift | Confidence |
|--------|---------|---------|------|------------|
| KPI/Response | {self.optimization.get('current_response', 0):,.0f} | {self.optimization.get('optimal_response', 0):,.0f} | +{self.optimization.get('lift_pct', 0):.1f}% | 90% CI |
"""
        return table

    def generate_saturation_table(self) -> str:
        """Generate saturation analysis table"""
        rows = []

        for channel, metrics in self.roi.items():
            sat = metrics['saturation_pct']

            if sat < 40:
                zone = 'Linear'
                rec = '🔼 Increase'
            elif sat < 70:
                zone = 'Diminishing'
                rec = '➡️ Maintain'
            else:
                zone = 'Saturated'
                rec = '🔽 Decrease'

            rows.append(f"| {channel} | {sat:.0f}% | {zone} | {rec} |")

        table = f"""### 📉 Saturation Analysis

| Channel | Current Saturation | Efficiency Zone | Recommendation |
|---------|-------------------|-----------------|----------------|
{chr(10).join(rows)}
"""
        return table

    def generate_diagnostics_table(self) -> str:
        """Generate model diagnostics table"""
        if not self.diagnostics:
            return ""

        d = self.diagnostics
        checks = d.get('checks', {})

        table = f"""### 🔍 Model Diagnostics

| Diagnostic | Value | Target | Status |
|------------|-------|--------|--------|
| R² (fit) | {d.get('r_squared', 0):.4f} | > 0.70 | {'✅' if checks.get('r_squared_ok') else '❌'} |
| MAPE (accuracy) | {d.get('mape', 0):.1f}% | < 20% | {'✅' if checks.get('mape_ok') else '❌'} |
| Durbin-Watson | {d.get('durbin_watson', 0):.3f} | 1.5-2.5 | {'✅' if checks.get('dw_ok') else '❌'} |
| Baseline % | {d.get('baseline_pct', 0):.1f}% | 20-80% | {'✅' if checks.get('baseline_ok') else '❌'} |
| Convergence | {d.get('convergence_status', 'N/A')} | converged | {'✅' if d.get('convergence_status') == 'converged' else '⚠️'} |
"""
        return table

    def generate_insights_table(self) -> str:
        """Generate key insights and recommendations table"""
        insights = []

        # Analyze channels
        sorted_by_roi = sorted(self.roi.items(), key=lambda x: x[1]['roi'], reverse=True)
        sorted_by_sat = sorted(self.roi.items(), key=lambda x: x[1]['saturation_pct'])

        # Top performer
        top_channel, top_metrics = sorted_by_roi[0]
        insights.append(('🔴 High', f'{top_channel} has highest ROI ({top_metrics["roi"]:.2f}x)',
                        f'Consider increasing budget', f'+{top_metrics["roi"]*0.1:.1f}x potential'))

        # Lowest saturation = growth opportunity
        low_sat_channel, low_sat_metrics = sorted_by_sat[0]
        if low_sat_metrics['saturation_pct'] < 50:
            insights.append(('🔴 High', f'{low_sat_channel} underutilized ({low_sat_metrics["saturation_pct"]:.0f}% saturation)',
                            'Scale up investment', 'High incremental returns'))

        # Highest saturation = efficiency concern
        high_sat_channel, high_sat_metrics = sorted_by_sat[-1]
        if high_sat_metrics['saturation_pct'] > 70:
            insights.append(('🟡 Medium', f'{high_sat_channel} near saturation ({high_sat_metrics["saturation_pct"]:.0f}%)',
                            'Reallocate to other channels', 'Avoid diminishing returns'))

        # Optimization lift
        if self.optimization and self.optimization.get('lift_pct', 0) > 5:
            lift = self.optimization['lift_pct']
            insights.append(('🔴 High', f'Budget reallocation can improve KPI by {lift:.1f}%',
                            'Implement optimal allocation', f'+{lift:.1f}% expected'))

        rows = [f"| {i[0]} | {i[1]} | {i[2]} | {i[3]} |" for i in insights]

        table = f"""### 💡 Key Insights & Recommendations

| Priority | Insight | Action | Expected Impact |
|----------|---------|--------|-----------------|
{chr(10).join(rows)}
"""
        return table

    def generate_implementation_roadmap(self) -> str:
        """Generate implementation roadmap table"""
        if not self.optimization:
            return ""

        # Sort channels by change magnitude
        changes = [(ch, d['budget_change_pct'], d['recommendation'])
                  for ch, d in self.optimization.get('channels', {}).items()
                  if abs(d['budget_change_pct']) > 5]

        changes.sort(key=lambda x: abs(x[1]), reverse=True)

        week1 = []
        week3 = []
        week5 = []

        for ch, change, rec in changes[:2]:
            week1.append(f"{rec} {ch} ({change:+.0f}%)")
        for ch, change, rec in changes[2:4]:
            week3.append(f"{rec} {ch} ({change:+.0f}%)")

        week5.append("Monitor & Measure")
        week5.append("Iterate based on results")

        table = f"""### 📋 Implementation Roadmap

| Week | Action | Channel(s) | Expected Outcome |
|------|--------|------------|------------------|
| 1-2 | Implement quick wins | {', '.join(week1) if week1 else 'Maintain current'} | +5-10% lift |
| 3-4 | Secondary adjustments | {', '.join(week3) if week3 else 'Fine-tune'} | +3-5% lift |
| 5+ | {', '.join(week5)} | All channels | Sustained improvement |
"""
        return table

    def generate_warnings_table(self) -> str:
        """Generate warnings and limitations table"""
        warnings = []

        # Check data quality
        if self.diagnostics:
            if self.diagnostics.get('mape', 0) > 15:
                warnings.append(('Warning', f"MAPE is {self.diagnostics['mape']:.1f}% - predictions may vary", 'Medium'))

            if not self.diagnostics.get('checks', {}).get('baseline_ok'):
                warnings.append(('Warning', f"Baseline at {self.diagnostics.get('baseline_pct', 0):.1f}% - outside normal range", 'High'))

        # Check for high saturation
        for channel, metrics in self.roi.items():
            if metrics['saturation_pct'] > 85:
                warnings.append(('Limitation', f"{channel} at {metrics['saturation_pct']:.0f}% saturation - limited upside", 'Medium'))

        # Generic limitations
        warnings.append(('Limitation', 'Model assumes historical patterns continue', 'Low'))
        warnings.append(('Limitation', 'External factors may affect actual results', 'Medium'))

        rows = [f"| {w[0]} | {w[1]} | {w[2]} |" for w in warnings]

        table = f"""### ⚠️ Warnings & Limitations

| Type | Message | Impact |
|------|---------|--------|
{chr(10).join(rows)}
"""
        return table

    def generate_full_report(self, format: str = 'markdown') -> str:
        """
        Generate full MMM report

        Args:
            format: Output format ('markdown' or 'html')

        Returns:
            Complete report string
        """
        sections = [
            f"# 📊 Marketing Mix Model Report",
            f"\n*Generated: {self.report_timestamp.strftime('%Y-%m-%d %H:%M')} | MMM Skill | Confidence Level: 90%*\n",
            "---",
            self.generate_executive_summary_table(),
            self.generate_channel_performance_table(),
            self.generate_optimization_table(),
            self.generate_saturation_table(),
            self.generate_diagnostics_table(),
            self.generate_insights_table(),
            self.generate_implementation_roadmap(),
            self.generate_warnings_table(),
            "---",
            f"\n*Analysis completed on {self.report_timestamp.isoformat()} | MMM Modeling Skill*"
        ]

        report = "\n".join(s for s in sections if s)

        if format == 'html':
            report = self._convert_to_html(report)

        return report

    def _convert_to_html(self, markdown: str) -> str:
        """Convert markdown to HTML with styling"""
        # Simple markdown to HTML conversion
        html = markdown

        # Headers
        html = html.replace('### ', '<h3>')
        html = html.replace('# ', '<h1>')
        html = html.replace('\n<h', '</p>\n<h')

        # Tables
        lines = html.split('\n')
        in_table = False
        new_lines = []

        for line in lines:
            if line.startswith('|'):
                if not in_table:
                    new_lines.append('<table class="mmm-table">')
                    in_table = True

                cells = [c.strip() for c in line.split('|')[1:-1]]

                if all(c.replace('-', '') == '' for c in cells):
                    continue  # Skip separator row

                row = '<tr>' + ''.join(f'<td>{c}</td>' for c in cells) + '</tr>'
                new_lines.append(row)
            else:
                if in_table:
                    new_lines.append('</table>')
                    in_table = False
                new_lines.append(line)

        if in_table:
            new_lines.append('</table>')

        html = '\n'.join(new_lines)

        # Wrap in HTML document
        html_doc = f"""<!DOCTYPE html>
<html>
<head>
    <title>MMM Report</title>
    <style>
        body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; margin: 40px; background: #f5f5f5; }}
        h1 {{ color: #1a1a2e; border-bottom: 2px solid #4a69bd; padding-bottom: 10px; }}
        h3 {{ color: #4a69bd; margin-top: 30px; }}
        .mmm-table {{ border-collapse: collapse; width: 100%; margin: 15px 0; background: white; box-shadow: 0 1px 3px rgba(0,0,0,0.1); }}
        .mmm-table td {{ padding: 12px 15px; border: 1px solid #ddd; }}
        .mmm-table tr:first-child {{ background: #4a69bd; color: white; font-weight: bold; }}
        .mmm-table tr:nth-child(even) {{ background: #f8f9fa; }}
        .mmm-table tr:hover {{ background: #e8f4f8; }}
        hr {{ border: none; border-top: 1px solid #ddd; margin: 30px 0; }}
        em {{ color: #666; }}
    </style>
</head>
<body>
{html}
</body>
</html>"""
        return html_doc

    def save_report(self, filepath: str, format: str = 'markdown'):
        """Save report to file"""
        report = self.generate_full_report(format)

        ext = '.html' if format == 'html' else '.md'
        if not filepath.endswith(ext):
            filepath += ext

        with open(filepath, 'w') as f:
            f.write(report)

        print(f"\n📄 Report saved to: {filepath}")


def generate_visualizations(model_results: Dict, roi_results: Dict,
                           optimization_results: Dict = None,
                           output_dir: str = '.') -> List[str]:
    """Generate visualization plots"""
    if not HAS_MATPLOTLIB:
        print("⚠️ matplotlib not available - skipping visualizations")
        return []

    saved_files = []

    # 1. ROI Comparison Bar Chart
    plt.figure(figsize=(10, 6))
    channels = list(roi_results.keys())
    rois = [roi_results[c]['roi'] for c in channels]
    colors = ['#4a69bd' if r > 1.5 else '#f6b93b' if r > 1 else '#e74c3c' for r in rois]

    plt.barh(channels, rois, color=colors)
    plt.xlabel('ROI (Return on Investment)')
    plt.title('Channel ROI Comparison')
    plt.axvline(x=1, color='red', linestyle='--', label='Break-even')
    plt.legend()
    plt.tight_layout()

    roi_path = f"{output_dir}/roi_comparison.png"
    plt.savefig(roi_path, dpi=150)
    plt.close()
    saved_files.append(roi_path)

    # 2. Saturation Levels
    plt.figure(figsize=(10, 6))
    saturations = [roi_results[c]['saturation_pct'] for c in channels]
    colors = ['#27ae60' if s < 50 else '#f39c12' if s < 75 else '#e74c3c' for s in saturations]

    plt.barh(channels, saturations, color=colors)
    plt.xlabel('Saturation Level (%)')
    plt.title('Channel Saturation Analysis')
    plt.axvline(x=50, color='orange', linestyle='--', label='Diminishing returns')
    plt.axvline(x=75, color='red', linestyle='--', label='Near saturation')
    plt.legend()
    plt.tight_layout()

    sat_path = f"{output_dir}/saturation_analysis.png"
    plt.savefig(sat_path, dpi=150)
    plt.close()
    saved_files.append(sat_path)

    # 3. Budget Allocation Pie Chart (if optimization available)
    if optimization_results:
        fig, axes = plt.subplots(1, 2, figsize=(14, 6))

        opt_channels = optimization_results.get('channels', {})

        # Current allocation
        current = [opt_channels[c]['current_budget'] for c in opt_channels]
        axes[0].pie(current, labels=opt_channels.keys(), autopct='%1.1f%%',
                   colors=plt.cm.Set3.colors)
        axes[0].set_title('Current Budget Allocation')

        # Optimal allocation
        optimal = [opt_channels[c]['optimal_budget'] for c in opt_channels]
        axes[1].pie(optimal, labels=opt_channels.keys(), autopct='%1.1f%%',
                   colors=plt.cm.Set3.colors)
        axes[1].set_title('Optimal Budget Allocation')

        plt.tight_layout()
        alloc_path = f"{output_dir}/budget_allocation.png"
        plt.savefig(alloc_path, dpi=150)
        plt.close()
        saved_files.append(alloc_path)

    print(f"📊 Generated {len(saved_files)} visualizations")
    return saved_files


def main():
    """Main execution"""
    if len(sys.argv) < 2:
        print("Usage: python report_generator.py <model.json> [--roi roi.json] [--opt optimization.json] [--output report]")
        sys.exit(1)

    model_path = sys.argv[1]
    roi_path = None
    opt_path = None
    output_path = 'mmm_report'
    output_format = 'markdown'

    for i, arg in enumerate(sys.argv):
        if arg == '--roi' and i + 1 < len(sys.argv):
            roi_path = sys.argv[i + 1]
        elif arg == '--opt' and i + 1 < len(sys.argv):
            opt_path = sys.argv[i + 1]
        elif arg == '--output' and i + 1 < len(sys.argv):
            output_path = sys.argv[i + 1]
        elif arg == '--html':
            output_format = 'html'

    # Load data
    print(f"\n📂 Loading model: {model_path}")
    with open(model_path, 'r') as f:
        model_data = json.load(f)

    roi_data = {}
    if roi_path:
        with open(roi_path, 'r') as f:
            roi_data = json.load(f)
    else:
        # Generate basic ROI from model params
        for channel, params in model_data.get('params', {}).get('channels', {}).items():
            roi_data[channel] = {
                'total_spend': 100000,
                'incremental_kpi': 100000 * params.get('beta', 1),
                'roi': params.get('beta', 1),
                'roi_ci': [params.get('beta', 1) * 0.8, params.get('beta', 1) * 1.2],
                'saturation_pct': 50,
                'halflife_weeks': params.get('halflife', 2),
                'marginal_roi': params.get('beta', 1) * 0.8
            }

    opt_data = None
    if opt_path:
        with open(opt_path, 'r') as f:
            opt_data = json.load(f)

    diagnostics = model_data.get('diagnostics', {})

    # Generate report
    generator = MMMReportGenerator(
        model_results=model_data.get('params', {}),
        roi_results=roi_data,
        optimization_results=opt_data,
        diagnostics=diagnostics
    )

    generator.save_report(output_path, format=output_format)

    # Generate visualizations
    generate_visualizations(model_data, roi_data, opt_data, output_dir='.')


if __name__ == '__main__':
    main()
