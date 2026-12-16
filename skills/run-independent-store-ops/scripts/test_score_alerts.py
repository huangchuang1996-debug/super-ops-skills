from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).with_name("score_alerts.py")


class ScoreAlertsTest(unittest.TestCase):
    def run_report(
        self, payload: dict, *extra_args: str
    ) -> subprocess.CompletedProcess[str]:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            input_path = root / "input.json"
            output_path = root / "report.md"
            input_path.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
            result = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPT),
                    "--input",
                    str(input_path),
                    "--out",
                    str(output_path),
                    *extra_args,
                ],
                text=True,
                capture_output=True,
                check=False,
            )
            if output_path.exists():
                result.report_text = output_path.read_text(encoding="utf-8")  # type: ignore[attr-defined]
            return result

    def test_renders_missing_evidence_and_approval_actions(self) -> None:
        payload = {
            "store": "example.com",
            "period": "daily",
            "generated_at": "2026-08-01T09:00:00+08:00",
            "observations": [
                {
                    "id": "paid-media-overspend",
                    "status": "alert",
                    "summary": "广告花费异常",
                    "observed_value": "Spend $100",
                    "source": "Google Ads",
                    "observed_at": "2026-08-01T09:00:00+08:00",
                    "approval_required": True,
                    "approval_action": "暂停活动 A",
                },
                {
                    "id": "inventory-sync",
                    "status": "unknown",
                    "summary": "只有商品前台库存状态",
                    "missing_evidence": ["available", "on_hand", "inventory updated_at"],
                    "evidence_source": "Shopify InventoryLevel",
                    "next_action": "导出库存明细",
                    "owner": "供应链负责人",
                },
            ],
        }
        result = self.run_report(payload)
        self.assertEqual(result.returncode, 0, result.stderr)
        report = result.report_text  # type: ignore[attr-defined]
        self.assertIn("## 待审批动作", report)
        self.assertIn("暂停活动 A", report)
        self.assertIn("缺失证据：available、on_hand、inventory updated_at", report)
        self.assertIn("应补来源：Shopify InventoryLevel", report)
        self.assertIn("补数动作：导出库存明细", report)
        self.assertIn("负责人：供应链负责人", report)

    def test_exceptions_only_hides_normal_and_empty_p2_sections(self) -> None:
        payload = {
            "store": "example.com",
            "period": "daily",
            "generated_at": "2026-08-01T09:00:00+08:00",
            "observations": [
                {
                    "id": "sales-order-anomalies",
                    "status": "ok",
                    "summary": "订单正常",
                }
            ],
        }
        result = self.run_report(payload, "--exceptions-only")
        self.assertEqual(result.returncode, 0, result.stderr)
        report = result.report_text  # type: ignore[attr-defined]
        self.assertNotIn("## 运营排期", report)
        self.assertNotIn("## 已验证正常", report)
        self.assertIn("## 未验证与数据限制", report)

    def test_rejects_approval_fields_on_unknown_item(self) -> None:
        payload = {
            "store": "example.com",
            "period": "daily",
            "generated_at": "2026-08-01T09:00:00+08:00",
            "observations": [
                {
                    "id": "inventory-sync",
                    "status": "unknown",
                    "summary": "缺数据",
                    "approval_required": True,
                    "approval_action": "修改库存",
                }
            ],
        }
        result = self.run_report(payload)
        self.assertEqual(result.returncode, 2)
        self.assertIn("只有 alert 可以包含审批动作", result.stderr)


if __name__ == "__main__":
    unittest.main()
