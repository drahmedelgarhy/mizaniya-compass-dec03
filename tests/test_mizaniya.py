"""Unit & API Integration Tests for Mizaniya Compass (DEC-03)."""
import unittest

from backend.fiscal_simulator import ShockInputs, simulate_fiscal_shock
from backend.sandbox_llm import ITIDA_SANDBOX_MODELS, SovereignSandboxClient
from backend.temporal_rag import SECTION_ORDER, edit_single_section, generate_report, load_corpus


class TestMizaniyaCompass(unittest.TestCase):
    def test_corpus_18_official_sources_loaded(self):
        corpus = load_corpus()
        docs = corpus["documents"]
        self.assertEqual(len(docs), 18)
        for d in docs:
            self.assertTrue(d["title_ar"])
            self.assertTrue(d["title_en"])
            self.assertTrue(d["page_ref"])
            self.assertEqual(d["access_date"], "2026-12-13")
            self.assertGreaterEqual(len(d["passages_ar"]), 1)
            self.assertGreaterEqual(len(d["passages_en"]), 1)

    def test_all_11_mandatory_sections_and_bilingual_parity(self):
        report = generate_report(
            query="تطورات أسعار الفائدة العالمية والمحلية على خدمة الدين",
            query_en="Global and local interest rate impact on Egypt debt service",
            shock={"rate_bps": 150, "brent_usd": 85, "wheat_usd": 260, "fx_pct": 2},
        )
        self.assertEqual(report["section_order"], SECTION_ORDER)
        self.assertEqual(len(report["sections"]), 11)
        for key in SECTION_ORDER:
            sec = report["sections"][key]
            self.assertTrue(len(sec["text_ar"]) > 20, f"Empty Arabic section {key}")
            self.assertTrue(len(sec["text_en"]) > 20, f"Empty English section {key}")
            self.assertGreaterEqual(len(sec["citations"]), 1)

    def test_granular_section_edit_and_isolated_regeneration(self):
        report = generate_report("تأثير ارتفاع أسعار النفط العالمية على الموازنة العامة")
        # Add an analyst note to section 'prior_studies' and edit 'knowledge_gaps'
        edit_single_section(report, "prior_studies", "note", note_ar="ملاحظة خاصة بمكتب الوزير")
        edit_single_section(report, "knowledge_gaps", "condense")
        condensed_snapshot = report["sections"]["knowledge_gaps"]["text_ar"]

        scenarios_before = report["sections"]["scenarios"]["text_ar"]

        # Regenerate ONLY 'fiscal_implications' under severe shock
        edit_single_section(
            report,
            "fiscal_implications",
            "regenerate",
            new_shock={"rate_bps": 250, "brent_usd": 102, "wheat_usd": 310, "fx_pct": 10},
        )
        # Verify other sections remain completely intact
        self.assertEqual(report["sections"]["prior_studies"]["note_ar"], "ملاحظة خاصة بمكتب الوزير")
        self.assertEqual(report["sections"]["knowledge_gaps"]["text_ar"], condensed_snapshot)
        self.assertEqual(report["sections"]["knowledge_gaps"]["mode"], "condensed")
        self.assertEqual(report["sections"]["scenarios"]["text_ar"], scenarios_before)
        self.assertIn("186.0", report["sections"]["fiscal_implications"]["text_ar"])

        # Also preserve analyst note when regenerating the same section
        edit_single_section(report, "fiscal_implications", "note", note_ar="مراجعة الخزانة")
        edit_single_section(
            report,
            "fiscal_implications",
            "regenerate",
            new_shock={"rate_bps": 0, "brent_usd": 78, "wheat_usd": 245, "fx_pct": 0},
        )
        self.assertEqual(report["sections"]["fiscal_implications"]["note_ar"], "مراجعة الخزانة")

    def test_fiscal_shock_monotonicity_and_alerts(self):
        base = simulate_fiscal_shock(ShockInputs(rate_bps=0, brent_usd=78, wheat_usd=245, fx_pct=0))
        mod = simulate_fiscal_shock(ShockInputs(rate_bps=150, brent_usd=92, wheat_usd=285, fx_pct=5))
        stress = simulate_fiscal_shock(ShockInputs(rate_bps=300, brent_usd=108, wheat_usd=335, fx_pct=12))

        self.assertEqual(base["alert"]["level"], "normal")
        self.assertEqual(stress["alert"]["level"], "critical")

        self.assertLess(base["deltas_bn_egp"]["interest"], mod["deltas_bn_egp"]["interest"])
        self.assertLess(mod["deltas_bn_egp"]["interest"], stress["deltas_bn_egp"]["interest"])

        self.assertLess(base["deltas_bn_egp"]["energy"], mod["deltas_bn_egp"]["energy"])
        self.assertLess(base["deltas_bn_egp"]["food"], stress["deltas_bn_egp"]["food"])
        self.assertLess(base["indicators"]["overall_deficit_pct_gdp"], stress["indicators"]["overall_deficit_pct_gdp"])
        self.assertLess(base["indicators"]["debt_fy2627_pct_gdp"], stress["indicators"]["debt_fy2627_pct_gdp"])

    def test_sovereign_sandbox_models_metadata(self):
        client = SovereignSandboxClient()
        meta = client.health_metadata()
        self.assertEqual(meta["supported_models"]["primary_generator"], "Qwen3.8-27B (FP8)")
        self.assertEqual(meta["supported_models"]["arabic_specialist"], "Karnak-6B-v1.0")
        self.assertIn("Qwen3-Reranker-4B", ITIDA_SANDBOX_MODELS.values())
        self.assertIn("Qwen3-Embedding-4B", ITIDA_SANDBOX_MODELS.values())

    def test_fastapi_endpoints(self):
        from backend.app import (
            ReportGeneratePayload,
            SectionEditPayload,
            ShockPayload,
            api_edit_section,
            api_generate_report,
            get_corpus,
            health,
            simulate,
        )

        self.assertEqual(health()["documents_indexed"], 18)
        self.assertEqual(len(get_corpus()["documents"]), 18)
        sim_out = simulate(ShockPayload(rate_bps=200, brent_usd=98, wheat_usd=300, fx_pct=5))
        self.assertIn("deltas_bn_egp", sim_out)
        rep = api_generate_report(
            ReportGeneratePayload(
                query="تطورات أسعار الفائدة والنفط",
                shock=ShockPayload(rate_bps=100, brent_usd=88, wheat_usd=250, fx_pct=0),
            )
        )
        self.assertEqual(len(rep["sections"]), 11)
        edited = api_edit_section(
            SectionEditPayload(report=rep, section_key="executive_summary", action="condense")
        )
        self.assertEqual(edited["sections"]["executive_summary"]["mode"], "condensed")


if __name__ == "__main__":
    unittest.main()
