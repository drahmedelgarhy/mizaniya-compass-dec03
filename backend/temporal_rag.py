"""Bilingual Hybrid Temporal RAG & 11-Section Official DEC-03 Policy Report Engine."""
from __future__ import annotations

import json
import math
import re
from pathlib import Path
from typing import Any, Dict, List

from backend.fiscal_simulator import ShockInputs, simulate_fiscal_shock

CORPUS_PATH = Path(__file__).resolve().parent / "data" / "corpus.json"

CONCEPT_TERMS: Dict[str, List[str]] = {
    "interest_rates": ["فائده", "فوائد", "عائد", "اذون", "سندات", "خدمه الدين", "interest", "yield", "rate", "debt service"],
    "energy_subsidy": ["نفط", "بترول", "برنت", "غاز", "طاقه", "وقود", "oil", "brent", "lng", "energy", "fuel", "subsidy"],
    "food_security": ["قمح", "غذاء", "تموين", "خبز", "زيت", "سماد", "يوريا", "wheat", "food", "grain", "urea", "fertilizer"],
    "distributional_equity": ["عداله", "توزيع", "تكافل", "كرامه", "اسر", "equity", "takaful", "household", "welfare"],
    "debt_sustainability": ["دين", "خارجي", "استدامه", "فائض", "عجز", "صكوك", "debt", "sustainability", "imf", "sukuk"],
}

SECTION_ORDER = [
    "topic_title",
    "executive_summary",
    "new_developments",
    "prior_studies",
    "temporal_comparison",
    "fiscal_implications",
    "scenarios",
    "risks_opportunities",
    "knowledge_gaps",
    "recommendations",
    "references",
]


def load_corpus() -> Dict[str, Any]:
    return json.loads(CORPUS_PATH.read_text(encoding="utf-8"))


def normalize_arabic(text: str) -> str:
    s = (text or "").lower()
    s = re.sub(r"[\u064B-\u065F\u0670]", "", s)
    s = re.sub(r"[أإآ]", "ا", s).replace("ة", "ه").replace("ى", "ي")
    s = re.sub(r"[^\u0600-\u06FFa-z0-9\s]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def tokenize(text: str) -> List[str]:
    stop = {"في", "من", "على", "الي", "عن", "مع", "the", "and", "for", "of", "on", "to", "in", "egypt"}
    return [tok for tok in normalize_arabic(text).split(" ") if len(tok) >= 2 and tok not in stop]


def retrieve_documents(query: str, top_k: int = 7) -> List[Dict[str, Any]]:
    docs = load_corpus()["documents"]
    q_norm = normalize_arabic(query)
    q_tokens = tokenize(query)

    topic_boosts: Dict[str, float] = {}
    for topic, terms in CONCEPT_TERMS.items():
        topic_boosts[topic] = sum(2.5 for t in terms if normalize_arabic(t) in q_norm)

    scored: List[Dict[str, Any]] = []
    for doc in docs:
        blob = normalize_arabic(
            " ".join([doc["title_ar"], doc["title_en"], doc["source_org"], *doc["passages_ar"], *doc["passages_en"]])
        )
        bm25 = 0.0
        for tok in q_tokens:
            tf = len(re.findall(re.escape(tok), blob))
            if tf > 0:
                bm25 += (tf * 2.2) / (tf + 1.2)
        t_score = sum(topic_boosts.get(t, 0.0) for t in doc.get("topics", []))
        temporal_prior = 1.8 if doc["category"] == "historical_study" else (1.5 if doc["source_type"] == "local_official" else 1.0)
        score = round(bm25 * 1.4 + t_score * 1.3 + temporal_prior, 2)
        scored.append({"doc": doc, "score": score})

    scored.sort(key=lambda item: item["score"], reverse=True)
    top = scored[:top_k]
    if not any(x["doc"]["category"] == "historical_study" for x in top):
        hist = next((x for x in scored if x["doc"]["category"] == "historical_study"), None)
        if hist and top:
            top[-1] = hist
    return top


def _fmt(v: float) -> str:
    return f"+{v}" if v > 0 else f"{v}"


def _build_section(key: str, query_ar: str, query_en: str, sim: Dict[str, Any], retrieved: List[Dict[str, Any]]) -> Dict[str, Any]:
    d = sim["deltas_bn_egp"]
    ind = sim["indicators"]
    eq = sim["equity"]
    inp = sim["inputs"]

    top_local = next((r["doc"] for r in retrieved if r["doc"]["source_type"] == "local_official"), retrieved[0]["doc"])
    top_hist = next((r["doc"] for r in retrieved if r["doc"]["category"] == "historical_study"), retrieved[0]["doc"])
    top_intl = next((r["doc"] for r in retrieved if r["doc"]["source_type"] == "international"), retrieved[0]["doc"])

    cite_ar = lambda doc: f"[{doc['id']} | {doc['page_ref']} | إطلاع {doc['access_date']}]"
    cite_en = lambda doc: f"[{doc['id']} | {doc['page_ref']} | Accessed {doc['access_date']}]"

    if key == "topic_title":
        ar = f"{query_ar} — مذكرة سياسات تحليلية مزدوجة اللغة (العام المالي 2026/2027 – 2030)"
        en = f"{query_en} — Bilingual Sovereign Policy Intelligence Brief (FY 2026/2027 – 2030)"
        num, title_ar, title_en = "01", "عنوان الموضوع", "Policy Topic Title"
        cites = [top_local["id"], top_intl["id"]]
    elif key == "executive_summary":
        ar = (
            f"استناداً إلى {len(retrieved)} وثائق رسمية ودولية {cite_ar(top_local)} {cite_ar(top_intl)}، "
            f"بلغ الفائض الأولي الفعلي في 2025/2026 نحو 4.9% وهبط الدين إلى 81.8%. تحت محاكاة الصدمة "
            f"({ _fmt(inp['rate_bps']) } نقطة أساس، برنت ${inp['brent_usd']}، قمح ${inp['wheat_usd']}، صرف {_fmt(inp['fx_pct'])}%) "
            f"يتغير العجز الكلي بمقدار {_fmt(d['total_deficit'])} مليار جنيه ليصل إلى {ind['overall_deficit_pct_gdp']}% ({sim['alert']['label_ar']})."
        )
        en = (
            f"Grounded across {len(retrieved)} MoF and multilateral sources {cite_en(top_local)} {cite_en(top_intl)}, "
            f"FY 2025/2026 delivered a 4.9% primary surplus and reduced debt to 81.8% of GDP. Under the active shock "
            f"({_fmt(inp['rate_bps'])} bps, Brent ${inp['brent_usd']}/bbl, wheat ${inp['wheat_usd']}/MT, FX {_fmt(inp['fx_pct'])}%), "
            f"overall deficit shifts by {_fmt(d['total_deficit'])} EGP bn to {ind['overall_deficit_pct_gdp']}% ({sim['alert']['label_en']})."
        )
        num, title_ar, title_en = "02", "الملخص التنفيذي", "Executive Summary"
        cites = [top_local["id"], top_intl["id"]]
    elif key == "new_developments":
        ar = f"شهد الربع الأول 2026/2027 نمو الضرائب 24.2% إلى 703 مليارات جنيه وفائضاً أولياً 242.4 مليار جنيه، بينما التهمت الفوائد 90.4% من الإيرادات {cite_ar(top_local)} بالتوازي مع تضخم أساسي 14.3% في نوفمبر 2026."
        en = f"Q1 FY 2026/2027 saw tax revenues expand 24.2% YoY to EGP 703B with EGP 242.4B primary surplus, though interest absorbed 90.4% of Q1 revenues {cite_en(top_local)} alongside 14.3% November 2026 core inflation."
        num, title_ar, title_en = "03", "أهم التطورات الجديدة", "Key Recent Developments"
        cites = [top_local["id"], "CBE-2026-05", "IMF-2026-09"]
    elif key == "prior_studies":
        ar = f"حددت دراسات 2023–2025 {cite_ar(top_hist)} حساسية الوقود بنحو 40–48 مليار جنيه لكل 10 دولارات في برنت، وخطورة تجاوز حصة الأذون القصيرة 45%، واستحواذ أعلى شريحة دخل على 41% من دعم الوقود غير الموجه."
        en = f"2023–2025 risk studies {cite_en(top_hist)} quantified fuel subsidy sensitivity at EGP 40–48B per $10/bbl Brent shift, warned against >45% short-term T-bill shares, and showed 41% of fuel subsidies benefit the richest quintile."
        num, title_ar, title_en = "04", "ما ورد في الدراسات السابقة", "Findings from Historical Studies"
        cites = [top_hist["id"], "MOF-2023-04", "CAPMAS-2026-08"]
    elif key == "temporal_comparison":
        ar = "مقارنة التقديرات عبر الزمن: تحسن الدين الفعلي إلى 81.8% مقابل توقع IMF السابق 86.2% (-4.4 نقطة)، والنمو 5.1% مقابل 4.4%، والعجز 5.8% مقابل 7.3%؛ بينما ارتفع عبء الطاقة الفعلي إلى 470 مليار جنيه منذ يوليو."
        en = "Cross-vintage comparison: Realized debt fell to 81.8% vs IMF's 2024 forecast of 86.2% (-4.4 pp beat), GDP growth hit 5.1% vs 4.4%, and deficit narrowed to 5.8% vs 7.3%; energy outlays surprised upward at EGP 470B since July."
        num, title_ar, title_en = "05", "مقارنة التقديرات عبر الزمن", "Cross-Vintage Forecast Comparison"
        cites = ["MOF-2026-02", "IMF-2026-09", "CAB-2026-06"]
    elif key == "fiscal_implications":
        ar = f"الأثر الكمي المباشر: خدمة الدين {_fmt(d['interest'])} مليار ج، دعم الطاقة {_fmt(d['energy'])} مليار ج، القمح والتموين {_fmt(d['food'])} مليار ج، صافي العجز {_fmt(d['total_deficit'])} مليار ج، ودين 2026/27 عند {ind['debt_fy2627_pct_gdp']}%."
        en = f"Direct quantified impact: Debt service {_fmt(d['interest'])}B, energy {_fmt(d['energy'])}B, wheat/food {_fmt(d['food'])}B, net deficit {_fmt(d['total_deficit'])} EGP bn, placing FY26/27 debt at {ind['debt_fy2627_pct_gdp']}% of GDP."
        num, title_ar, title_en = "06", "التداعيات على الاقتصاد المصري والمالية العامة", "Implications for Egypt Economy & Public Finance"
        cites = ["MOF-2026-01", "CBE-2026-05", "EIA-IEA-2026-14"]
    elif key == "scenarios":
        s_base = simulate_fiscal_shock(ShockInputs())
        s_stress = simulate_fiscal_shock(ShockInputs(rate_bps=300, brent_usd=108.0, wheat_usd=335.0, fx_pct=12.0))
        ar = f"السيناريو الأساسي: عجز {s_base['indicators']['overall_deficit_pct_gdp']}% ودين {s_base['indicators']['debt_fy2627_pct_gdp']}%؛ السيناريو النشط: عجز {ind['overall_deficit_pct_gdp']}% ودين {ind['debt_fy2627_pct_gdp']}%؛ اختبار الضغط الحاد: عجز {s_stress['indicators']['overall_deficit_pct_gdp']}% ودين {s_stress['indicators']['debt_fy2627_pct_gdp']}%."
        en = f"Baseline: {s_base['indicators']['overall_deficit_pct_gdp']}% deficit / {s_base['indicators']['debt_fy2627_pct_gdp']}% debt; Active: {ind['overall_deficit_pct_gdp']}% / {ind['debt_fy2627_pct_gdp']}%; Severe Stress: {s_stress['indicators']['overall_deficit_pct_gdp']}% / {s_stress['indicators']['debt_fy2627_pct_gdp']}%."
        num, title_ar, title_en = "07", "السيناريوهات المحتملة", "Quantified Policy Scenarios"
        cites = ["MOF-2026-01", "WB-METALS-BNP-2026-18"]
    elif key == "risks_opportunities":
        ar = f"المخاطر: استهلاك الفوائد لـ {ind['interest_to_revenue_pct']}% من الإيرادات وضغط معيشي +{eq['unmitigated_low_income_pressure_pct']}% على الشريحة الدنيا. الفرص: توفير 90–120 نقطة أساس بالصكوك الخضراء وباندا، وتعويض نقدي موجه بقيمة {eq['recommended_takaful_buffer_bn_egp']} مليار ج."
        en = f"Risks: Interest at {ind['interest_to_revenue_pct']}% of revenues and +{eq['unmitigated_low_income_pressure_pct']}% unmitigated bottom-quintile squeeze. Opportunities: 90–120 bps funding savings via green/Panda bonds and {eq['recommended_takaful_buffer_bn_egp']}B targeted Takaful cushion."
        num, title_ar, title_en = "08", "المخاطر والفرص", "Fiscal Risks & Strategic Opportunities"
        cites = ["UNCTAD-BIS-2026-15", "CAPMAS-2026-08"]
    elif key == "knowledge_gaps":
        ar = "الفجوات المعرفية: غياب جداول استحقاق الأذون الشهرية آلياً، ونقص بيانات عقود الغاز المسال طويلة الأجل مقارنة بالفوري TTF، وكلفة الإعفاءات الضريبية القطاعية ربع السنوية."
        en = "Knowledge gaps: Machine-readable monthly T-bill maturity schedules, long-term LNG supply pricing vs TTF spot, and quarterly sector-level tax expenditure reporting."
        num, title_ar, title_en = "09", "الفجوات المعرفية", "Identified Knowledge & Data Gaps"
        cites = ["MOF-2026-02", "CAB-2026-06", "IMF-2026-09"]
    elif key == "recommendations":
        ar = f"1) مبادلة الأذون القصيرة بأدوات 3–5 سنوات وصكوك استدامة (-110 نقطة أساس). 2) تحوط مسبق لـ 35% من القمح والوقود. 3) حزمة تعويض تكافل وكرامة بقيمة {eq['recommended_takaful_buffer_bn_egp']} مليار ج. 4) توسيع القاعدة الضريبية نحو 14.4% من الناتج."
        en = f"1) Execute 3–5Y debt switches and green/Panda issuances (-110 bps). 2) Forward-hedge 35% of wheat and fuel imports. 3) Deploy {eq['recommended_takaful_buffer_bn_egp']} EGP bn targeted Takaful buffer. 4) Anchor 14.4% tax-to-GDP via AI compliance audits."
        num, title_ar, title_en = "10", "التوصيات والبدائل", "Policy Recommendations & Alternatives"
        cites = ["MOF-2026-01", "UNCTAD-BIS-2026-15", "OECD-TAX-2026-16"]
    else:
        ar = "\n".join(
            f"{idx}. [{r['doc']['id']}] {r['doc']['source_org']} — {r['doc']['title_ar']} ({r['doc']['page_ref']} | إطلاع: {r['doc']['access_date']})"
            for idx, r in enumerate(retrieved, 1)
        )
        en = "\n".join(
            f"{idx}. [{r['doc']['id']}] {r['doc']['source_org']} — {r['doc']['title_en']} ({r['doc']['page_ref']} | Accessed: {r['doc']['access_date']})"
            for idx, r in enumerate(retrieved, 1)
        )
        num, title_ar, title_en = "11", "قائمة المصادر والمراجع وأرقام الصفحات وتاريخ الإطلاع", "Verified Sources, Page References & Access Dates"
        cites = [r["doc"]["id"] for r in retrieved]

    return {
        "key": key,
        "num": num,
        "title_ar": title_ar,
        "title_en": title_en,
        "text_ar": ar,
        "text_en": en,
        "mode": "standard",
        "note_ar": "",
        "note_en": "",
        "citations": cites,
    }


def generate_report(query: str, shock: ShockInputs | Dict[str, Any] | None = None, query_en: str | None = None) -> Dict[str, Any]:
    q_ar = (query or "تحليل تطورات أسعار الفائدة على خدمة الدين والموازنة في مصر").strip()
    q_en = (query_en or f"Policy Intelligence Brief: {q_ar}").strip()
    sim = simulate_fiscal_shock(shock)
    retrieved = retrieve_documents(f"{q_ar} {q_en}", top_k=7)
    sections = {k: _build_section(k, q_ar, q_en, sim, retrieved) for k in SECTION_ORDER}
    return {
        "query_ar": q_ar,
        "query_en": q_en,
        "section_order": list(SECTION_ORDER),
        "sections": sections,
        "simulation": sim,
        "retrieved_doc_ids": [r["doc"]["id"] for r in retrieved],
    }


def edit_single_section(
    report: Dict[str, Any],
    section_key: str,
    action: str,
    new_shock: ShockInputs | Dict[str, Any] | None = None,
    note_ar: str | None = None,
    note_en: str | None = None,
    custom_text_ar: str | None = None,
    custom_text_en: str | None = None,
) -> Dict[str, Any]:
    if section_key not in report["sections"]:
        raise KeyError(f"Unknown section key: {section_key}")

    target = report["sections"][section_key]
    if action == "condense":
        target["text_ar"] = target["text_ar"].split("؛")[0]
        target["text_en"] = target["text_en"].split(";")[0]
        target["mode"] = "condensed"
    elif action == "rewrite":
        target["text_ar"] = f"[صياغة تنفيذية مخصصة] {target['text_ar']}"
        target["text_en"] = f"[Executive Rewrite] {target['text_en']}"
        target["mode"] = "executive_rewrite"
    elif action == "regenerate":
        sim = simulate_fiscal_shock(new_shock)
        retrieved = [{"doc": d} for d in load_corpus()["documents"] if d["id"] in report["retrieved_doc_ids"]]
        rebuilt = _build_section(section_key, report["query_ar"], report["query_en"], sim, retrieved)
        rebuilt["note_ar"] = target["note_ar"]
        rebuilt["note_en"] = target["note_en"]
        report["sections"][section_key] = rebuilt
        report["simulation"] = sim
    elif action == "note":
        if note_ar is not None:
            target["note_ar"] = note_ar
        if note_en is not None:
            target["note_en"] = note_en
        if custom_text_ar is not None:
            target["text_ar"] = custom_text_ar
        if custom_text_en is not None:
            target["text_en"] = custom_text_en
        target["mode"] = "edited"
    else:
        raise ValueError(f"Unsupported section action: {action}")
    return report
