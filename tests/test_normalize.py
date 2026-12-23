"""Unit tests for tender normalization utilities."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "intel"))

import normalize  # noqa: E402


class TestRelevance(unittest.TestCase):
    def test_relevant_procurement_titles(self) -> None:
        self.assertTrue(normalize.is_relevant("Supply of Drinking Water Cooler 80/120 LPH IS 1475"))
        self.assertTrue(normalize.is_relevant("Water Cooler (V4) ISI marked 40 Ltrs"))
        self.assertTrue(normalize.is_relevant("Storage type water cooler 60 LPH"))
        self.assertTrue(normalize.is_relevant("Water cooler cum RO purifier"))

    def test_rejects_noise_and_services(self) -> None:
        self.assertFalse(normalize.is_relevant(""))
        self.assertFalse(normalize.is_relevant("AMC and repair of water cooler"))
        self.assertFalse(normalize.is_relevant("Annual maintenance services for water coolers"))
        self.assertFalse(normalize.is_relevant("Kitchen exhaust fan"))


class TestCapacity(unittest.TestCase):
    def test_extracts_capacity_with_and_without_capture_groups(self) -> None:
        cap, matched = normalize.extract_capacity("Drinking Water Cooler 120 LPH")
        self.assertEqual(cap, 120)
        self.assertIn("120", matched)

        cap300, _ = normalize.extract_capacity("Water Cooler 300 LPH IS 1475")
        self.assertEqual(cap300, 300)

        cap80, _ = normalize.extract_capacity("Commercial Water Cooler 80 l/hr")
        self.assertEqual(cap80, 80)

    def test_missing_capacity_returns_none(self) -> None:
        self.assertEqual(normalize.extract_capacity("Office chairs"), (None, ""))


class TestStateAndSegment(unittest.TestCase):
    def test_extract_state_from_portal_code(self) -> None:
        self.assertEqual(normalize.extract_state("ignored", "up:gem"), "Uttar Pradesh")
        self.assertEqual(normalize.extract_state("ignored", "rj"), "Rajasthan")

    def test_extract_state_from_text(self) -> None:
        self.assertEqual(normalize.extract_state("Municipal Corporation Lucknow"), "Uttar Pradesh")
        self.assertIsNone(normalize.extract_state("Unknown buyer"))

    def test_extract_segment(self) -> None:
        self.assertEqual(normalize.extract_segment("Northern Railway", "Ministry of Railways"), "Railways")
        self.assertEqual(normalize.extract_segment("HQ Command", "Ministry of Defence"), "Defence/Forces")


class TestSellerAndMoney(unittest.TestCase):
    def test_classify_seller(self) -> None:
        self.assertEqual(normalize.classify_seller("ABC Industries Pvt Ltd", "OEM"), "OEM")
        self.assertEqual(normalize.classify_seller("Local Distributors LLP", ""), "Distributor")

    def test_is_msme(self) -> None:
        self.assertTrue(normalize.is_msme("Registered MSME / UDYAM vendor"))
        self.assertFalse(normalize.is_msme("Large enterprise"))

    def test_parse_money(self) -> None:
        self.assertEqual(normalize.parse_money("₹1,25,000"), 125000.0)
        self.assertEqual(normalize.parse_money("4500.50"), 4500.5)
        self.assertIsNone(normalize.parse_money(None))
        self.assertIsNone(normalize.parse_money("N/A"))

    def test_format_inr(self) -> None:
        self.assertEqual(normalize.format_inr(None), "-")
        self.assertEqual(normalize.format_inr(45000), "₹45,000")
        self.assertEqual(normalize.format_inr(250000), "₹2.50 L")
        self.assertEqual(normalize.format_inr(25000000), "₹2.50 Cr")


if __name__ == "__main__":
    unittest.main()
