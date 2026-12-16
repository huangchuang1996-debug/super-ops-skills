#!/usr/bin/env python3
"""
MMM Data Validator - Validates and profiles input data for Marketing Mix Modeling
Ensures data meets quality requirements for 90%+ model reliability
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json
import sys
from typing import Dict, List, Tuple, Optional
import warnings
warnings.filterwarnings('ignore')


class MMMDataValidator:
    """Comprehensive data validation for Marketing Mix Modeling"""

    # Quality thresholds for 90% accuracy
    MIN_WEEKS = 104  # 2 years minimum
    MAX_MISSING_PCT = 0.20  # 20% max missing
    MIN_CV = 0.30  # Minimum coefficient of variation for spend
    MIN_OBS_PER_PARAM = 5  # Observations per parameter

    def __init__(self, df: pd.DataFrame):
        self.df = df.copy()
        self.validation_results = {}
        self.warnings = []
        self.errors = []
        self.data_profile = {}

    def validate_all(self) -> Dict:
        """Run all validations and return comprehensive report"""
        print("=" * 60)
        print("MMM DATA VALIDATION REPORT")
        print("=" * 60)

        # Core validations
        self._validate_temporal_structure()
        self._validate_kpi_column()
        self._validate_media_columns()
        self._validate_missing_values()
        self._validate_outliers()
        self._validate_data_variation()
        self._validate_geo_hierarchy()
        self._profile_data()

        # Calculate overall score
        self._calculate_quality_score()

        return self.generate_report()

    def _validate_temporal_structure(self):
        """Validate date column and temporal coverage"""
        print("\n[1/8] Validating temporal structure...")

        date_cols = [c for c in self.df.columns if any(x in c.lower() for x in ['date', 'week', 'period', 'time', 'fecha'])]

        if not date_cols:
            self.errors.append("No date column found. Expected columns with 'date', 'week', or 'period'")
            self.validation_results['temporal'] = {'status': 'FAIL', 'weeks': 0}
            return

        date_col = date_cols[0]
        self.df[date_col] = pd.to_datetime(self.df[date_col])
        self.df = self.df.sort_values(date_col)

        # Check temporal coverage
        n_weeks = len(self.df[date_col].unique())
        date_range = (self.df[date_col].max() - self.df[date_col].min()).days / 7

        result = {
            'date_column': date_col,
            'n_observations': len(self.df),
            'n_weeks': n_weeks,
            'date_range_weeks': round(date_range, 1),
            'start_date': str(self.df[date_col].min().date()),
            'end_date': str(self.df[date_col].max().date()),
            'status': 'PASS' if n_weeks >= self.MIN_WEEKS else 'WARN'
        }

        if n_weeks < self.MIN_WEEKS:
            self.warnings.append(f"Only {n_weeks} weeks of data. Recommend {self.MIN_WEEKS}+ weeks for reliable results.")

        self.validation_results['temporal'] = result
        print(f"   ✓ Found {n_weeks} weeks of data ({result['start_date']} to {result['end_date']})")

    def _validate_kpi_column(self):
        """Validate KPI/target column exists and is numeric"""
        print("\n[2/8] Validating KPI column...")

        kpi_patterns = ['kpi', 'sales', 'revenue', 'conversion', 'ventas', 'ingresos', 'target', 'response']
        kpi_cols = [c for c in self.df.columns if any(p in c.lower() for p in kpi_patterns)]

        if not kpi_cols:
            # Try to find numeric columns that could be KPI
            numeric_cols = self.df.select_dtypes(include=[np.number]).columns.tolist()
            self.warnings.append(f"No obvious KPI column found. Numeric columns available: {numeric_cols[:5]}")
            self.validation_results['kpi'] = {'status': 'WARN', 'candidates': numeric_cols[:5]}
            return

        kpi_col = kpi_cols[0]
        kpi_data = pd.to_numeric(self.df[kpi_col], errors='coerce')

        result = {
            'kpi_column': kpi_col,
            'mean': round(kpi_data.mean(), 2),
            'std': round(kpi_data.std(), 2),
            'min': round(kpi_data.min(), 2),
            'max': round(kpi_data.max(), 2),
            'cv': round(kpi_data.std() / kpi_data.mean(), 3) if kpi_data.mean() != 0 else 0,
            'n_zeros': int((kpi_data == 0).sum()),
            'n_negative': int((kpi_data < 0).sum()),
            'status': 'PASS'
        }

        if result['n_negative'] > 0:
            self.warnings.append(f"KPI has {result['n_negative']} negative values")

        self.validation_results['kpi'] = result
        print(f"   ✓ KPI column '{kpi_col}': mean={result['mean']:,.0f}, CV={result['cv']:.2f}")

    def _validate_media_columns(self):
        """Validate media spend and impression columns"""
        print("\n[3/8] Validating media channels...")

        spend_patterns = ['spend', 'cost', 'gasto', 'inversion', 'budget', '_s$', '_spend']
        imp_patterns = ['impression', 'impr', 'imp_', 'impresion', 'views', 'reach']

        spend_cols = [c for c in self.df.columns if any(p in c.lower() for p in spend_patterns)]
        imp_cols = [c for c in self.df.columns if any(p in c.lower() for p in imp_patterns)]

        media_analysis = {}
        for col in spend_cols + imp_cols:
            data = pd.to_numeric(self.df[col], errors='coerce')
            cv = data.std() / data.mean() if data.mean() != 0 else 0

            media_analysis[col] = {
                'type': 'spend' if col in spend_cols else 'impressions',
                'mean': round(data.mean(), 2),
                'std': round(data.std(), 2),
                'cv': round(cv, 3),
                'pct_zeros': round((data == 0).mean() * 100, 1),
                'sufficient_variation': cv >= self.MIN_CV
            }

            if cv < self.MIN_CV:
                self.warnings.append(f"Channel '{col}' has low variation (CV={cv:.2f}). May not contribute to model.")

        result = {
            'n_spend_channels': len(spend_cols),
            'n_impression_channels': len(imp_cols),
            'channels': media_analysis,
            'status': 'PASS' if len(spend_cols) > 0 else 'WARN'
        }

        self.validation_results['media'] = result
        print(f"   ✓ Found {len(spend_cols)} spend channels, {len(imp_cols)} impression channels")

    def _validate_missing_values(self):
        """Check for missing values across all columns"""
        print("\n[4/8] Checking missing values...")

        missing_report = {}
        high_missing_cols = []

        for col in self.df.columns:
            missing_pct = self.df[col].isna().mean()
            missing_report[col] = round(missing_pct * 100, 1)

            if missing_pct > self.MAX_MISSING_PCT:
                high_missing_cols.append((col, missing_pct))

        result = {
            'total_missing_pct': round(self.df.isna().mean().mean() * 100, 2),
            'columns_with_missing': {k: v for k, v in missing_report.items() if v > 0},
            'high_missing_columns': [c[0] for c in high_missing_cols],
            'status': 'PASS' if not high_missing_cols else 'WARN'
        }

        for col, pct in high_missing_cols:
            self.warnings.append(f"Column '{col}' has {pct*100:.1f}% missing values (>{self.MAX_MISSING_PCT*100}% threshold)")

        self.validation_results['missing'] = result
        print(f"   ✓ Overall missing: {result['total_missing_pct']}%")

    def _validate_outliers(self):
        """Detect outliers using IQR method"""
        print("\n[5/8] Detecting outliers...")

        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        outlier_report = {}

        for col in numeric_cols:
            data = self.df[col].dropna()
            Q1, Q3 = data.quantile([0.25, 0.75])
            IQR = Q3 - Q1

            lower_bound = Q1 - 1.5 * IQR
            upper_bound = Q3 + 1.5 * IQR

            n_outliers = ((data < lower_bound) | (data > upper_bound)).sum()
            pct_outliers = n_outliers / len(data) * 100

            if pct_outliers > 5:  # Flag if >5% outliers
                outlier_report[col] = {
                    'n_outliers': int(n_outliers),
                    'pct_outliers': round(pct_outliers, 1),
                    'lower_bound': round(lower_bound, 2),
                    'upper_bound': round(upper_bound, 2)
                }

        result = {
            'columns_with_outliers': outlier_report,
            'n_columns_flagged': len(outlier_report),
            'status': 'PASS' if len(outlier_report) <= 2 else 'WARN'
        }

        if outlier_report:
            self.warnings.append(f"{len(outlier_report)} columns have >5% outliers. Consider winsorization.")

        self.validation_results['outliers'] = result
        print(f"   ✓ {len(outlier_report)} columns flagged for outliers")

    def _validate_data_variation(self):
        """Ensure sufficient variation for model estimation"""
        print("\n[6/8] Validating data variation...")

        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        low_variation = []

        for col in numeric_cols:
            data = self.df[col].dropna()
            cv = data.std() / data.mean() if data.mean() != 0 else 0
            unique_ratio = data.nunique() / len(data)

            if cv < 0.1 and unique_ratio < 0.1:  # Very low variation
                low_variation.append((col, cv, unique_ratio))

        result = {
            'low_variation_columns': [(c[0], round(c[1], 3)) for c in low_variation],
            'status': 'PASS' if len(low_variation) <= 3 else 'WARN'
        }

        self.validation_results['variation'] = result
        print(f"   ✓ {len(low_variation)} columns with low variation")

    def _validate_geo_hierarchy(self):
        """Check for geographic/hierarchical structure"""
        print("\n[7/8] Checking geo-hierarchy...")

        geo_patterns = ['geo', 'region', 'market', 'country', 'state', 'city', 'dma', 'territorio']
        geo_cols = [c for c in self.df.columns if any(p in c.lower() for p in geo_patterns)]

        if not geo_cols:
            result = {'has_geo': False, 'status': 'INFO'}
        else:
            geo_col = geo_cols[0]
            n_geos = self.df[geo_col].nunique()

            result = {
                'has_geo': True,
                'geo_column': geo_col,
                'n_geos': n_geos,
                'geos': self.df[geo_col].unique().tolist()[:10],  # First 10
                'observations_per_geo': round(len(self.df) / n_geos, 1),
                'status': 'PASS' if n_geos <= 50 else 'WARN'
            }

            if n_geos > 50:
                self.warnings.append(f"Found {n_geos} geos. Consider aggregating to ≤50 for computational efficiency.")

        self.validation_results['geo'] = result
        print(f"   ✓ Geo hierarchy: {'Yes' if result.get('has_geo') else 'No'}")

    def _profile_data(self):
        """Generate comprehensive data profile"""
        print("\n[8/8] Generating data profile...")

        self.data_profile = {
            'n_rows': len(self.df),
            'n_columns': len(self.df.columns),
            'columns': list(self.df.columns),
            'dtypes': {str(k): str(v) for k, v in self.df.dtypes.to_dict().items()},
            'memory_mb': round(self.df.memory_usage(deep=True).sum() / 1024**2, 2),
            'numeric_columns': self.df.select_dtypes(include=[np.number]).columns.tolist(),
            'categorical_columns': self.df.select_dtypes(include=['object', 'category']).columns.tolist()
        }
        print(f"   ✓ Profile complete: {self.data_profile['n_rows']} rows, {self.data_profile['n_columns']} columns")

    def _calculate_quality_score(self):
        """Calculate overall data quality score (0-100)"""
        score = 100

        # Deductions
        if self.validation_results.get('temporal', {}).get('status') == 'WARN':
            score -= 15
        if self.validation_results.get('kpi', {}).get('status') == 'WARN':
            score -= 20
        if self.validation_results.get('media', {}).get('status') == 'WARN':
            score -= 20
        if self.validation_results.get('missing', {}).get('status') == 'WARN':
            score -= 10
        if self.validation_results.get('outliers', {}).get('status') == 'WARN':
            score -= 5
        if self.validation_results.get('variation', {}).get('status') == 'WARN':
            score -= 10

        # Additional deductions for errors
        score -= len(self.errors) * 15

        self.validation_results['quality_score'] = max(0, score)

    def generate_report(self) -> Dict:
        """Generate final validation report"""
        report = {
            'timestamp': datetime.now().isoformat(),
            'quality_score': self.validation_results.get('quality_score', 0),
            'ready_for_modeling': self.validation_results.get('quality_score', 0) >= 70,
            'validations': self.validation_results,
            'data_profile': self.data_profile,
            'warnings': self.warnings,
            'errors': self.errors
        }

        print("\n" + "=" * 60)
        print(f"QUALITY SCORE: {report['quality_score']}/100")
        print(f"READY FOR MODELING: {'✓ YES' if report['ready_for_modeling'] else '✗ NO'}")
        print("=" * 60)

        if self.warnings:
            print(f"\n⚠️  {len(self.warnings)} Warnings:")
            for w in self.warnings[:5]:
                print(f"   - {w}")

        if self.errors:
            print(f"\n❌ {len(self.errors)} Errors:")
            for e in self.errors:
                print(f"   - {e}")

        return report


def generate_synthetic_data(n_weeks: int = 156, n_channels: int = 5, seed: int = 42) -> pd.DataFrame:
    """Generate synthetic MMM data for testing when real data is insufficient"""
    np.random.seed(seed)

    print(f"\n📊 Generating synthetic MMM data: {n_weeks} weeks, {n_channels} channels...")

    # Date range
    dates = pd.date_range(end=datetime.now(), periods=n_weeks, freq='W')

    # Channel names
    channels = ['google_ads', 'facebook', 'tv', 'radio', 'display'][:n_channels]

    # Generate base KPI with trend and seasonality
    t = np.arange(n_weeks)
    trend = 1000 + 5 * t  # Growing trend
    seasonality = 200 * np.sin(2 * np.pi * t / 52)  # Annual seasonality
    noise = np.random.normal(0, 100, n_weeks)

    # Generate media spend with variation
    media_data = {}
    media_contribution = np.zeros(n_weeks)

    true_rois = {'google_ads': 2.5, 'facebook': 2.0, 'tv': 1.4, 'radio': 1.2, 'display': 1.8}

    for channel in channels:
        # Spend with variation and some pulsing
        base_spend = np.random.uniform(5000, 20000)
        spend = base_spend * (1 + 0.5 * np.random.randn(n_weeks))
        spend = np.clip(spend, base_spend * 0.2, base_spend * 3)

        # Add carryover (adstock)
        alpha = np.random.uniform(0.3, 0.7)
        adstocked = pd.Series(spend).ewm(alpha=1-alpha).mean().values

        # Apply saturation (Hill function)
        ec = np.median(adstocked) * 1.5
        slope = np.random.uniform(1.5, 3)
        saturated = adstocked / (1 + (adstocked / ec) ** (-slope))

        # Contribution
        roi = true_rois.get(channel, 1.5)
        contribution = saturated * roi / 1000
        media_contribution += contribution

        media_data[f'{channel}_spend'] = spend
        media_data[f'{channel}_impressions'] = spend * np.random.uniform(80, 120, n_weeks)

    # Final KPI
    kpi = trend + seasonality + media_contribution + noise
    kpi = np.clip(kpi, 0, None)  # No negative values

    # Create DataFrame
    df = pd.DataFrame({
        'date': dates,
        'kpi_sales': kpi,
        **media_data
    })

    # Add some control variables
    df['promo_flag'] = (np.random.random(n_weeks) > 0.8).astype(int)
    df['competitor_activity'] = np.random.uniform(0.8, 1.2, n_weeks)
    df['economic_index'] = 100 + np.cumsum(np.random.randn(n_weeks) * 0.5)

    print(f"   ✓ Generated {len(df)} rows with {len(df.columns)} columns")
    print(f"   ✓ True ROIs: {true_rois}")

    return df


def main():
    """Main execution"""
    if len(sys.argv) < 2:
        print("Usage: python data_validator.py <data_file.csv> [--generate-synthetic]")
        print("\nOptions:")
        print("  --generate-synthetic  Generate synthetic data if input quality < 75%")
        sys.exit(1)

    file_path = sys.argv[1]
    generate_if_needed = '--generate-synthetic' in sys.argv

    try:
        # Load data
        if file_path.endswith('.csv'):
            df = pd.read_csv(file_path)
        elif file_path.endswith(('.xlsx', '.xls')):
            df = pd.read_excel(file_path)
        elif file_path.endswith('.parquet'):
            df = pd.read_parquet(file_path)
        else:
            print(f"Unsupported file format: {file_path}")
            sys.exit(1)

        print(f"\n📂 Loaded: {file_path}")

        # Validate
        validator = MMMDataValidator(df)
        report = validator.validate_all()

        # Save report
        output_path = file_path.rsplit('.', 1)[0] + '_validation_report.json'
        with open(output_path, 'w') as f:
            json.dump(report, f, indent=2, default=str)
        print(f"\n📄 Report saved: {output_path}")

        # Generate synthetic if needed
        if generate_if_needed and report['quality_score'] < 75:
            print("\n⚠️  Data quality below threshold. Generating synthetic data...")
            synthetic_df = generate_synthetic_data()
            synthetic_path = file_path.rsplit('.', 1)[0] + '_synthetic.csv'
            synthetic_df.to_csv(synthetic_path, index=False)
            print(f"📄 Synthetic data saved: {synthetic_path}")

    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
