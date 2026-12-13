"""Quantitative Fiscal & Debt Sustainability Simulator for Egypt's Public Budget."""
from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Any

CORPUS_PATH = Path(__file__).resolve().parent / "data" / "corpus.json"


def load_baseline() -> Dict[str, Any]:
    data = json.loads(CORPUS_PATH.read_text(encoding="utf-8"))
    return data["metadata"]["fiscal_baseline"]


@dataclass
class ShockInputs:
    rate_bps: int = 0
    brent_usd: float = 78.0
    wheat_usd: float = 245.0
    fx_pct: float = 0.0


def _r1(val: float) -> float:
    return round(float(val), 1)


def simulate_fiscal_shock(params: ShockInputs | Dict[str, Any] | None = None) -> Dict[str, Any]:
    if params is None:
        inp = ShockInputs()
    elif isinstance(params, dict):
        inp = ShockInputs(
            rate_bps=int(params.get("rate_bps", 0)),
            brent_usd=float(params.get("brent_usd", 78.0)),
            wheat_usd=float(params.get("wheat_usd", 245.0)),
            fx_pct=float(params.get("fx_pct", 0.0)),
        )
    else:
        inp = params

    base = load_baseline()
    gdp = float(base["gdp_nominal_bn_egp"])
    fx_rate = float(base["baseline_fx_egp_usd"]) * (1.0 + inp.fx_pct / 100.0)

    interest_delta = _r1((inp.rate_bps / 100.0) * 58.0 + (inp.fx_pct / 100.0) * 410.0)
    brent_delta = inp.brent_usd - float(base["baseline_brent_usd"])
    energy_delta = _r1(brent_delta * 4.6 + (inp.fx_pct / 100.0) * 185.0)

    wheat_delta = inp.wheat_usd - float(base["baseline_wheat_usd_ton"])
    fx_ratio = fx_rate / float(base["baseline_fx_egp_usd"])
    food_delta = _r1(wheat_delta * 0.296 * fx_ratio + (inp.fx_pct / 100.0) * 115.0)

    revenue_offset = _r1(
        (inp.fx_pct * 4.2 if inp.fx_pct > 0 else inp.fx_pct * 2.5)
        + (brent_delta * 0.65 if brent_delta > 0 else brent_delta * 0.4)
    )

    primary_net_delta = _r1(energy_delta + food_delta - revenue_offset)
    total_deficit_delta = _r1(primary_net_delta + interest_delta)

    primary_surplus_pct = _r1(float(base["primary_surplus_target_pct_gdp"]) - (primary_net_delta / gdp) * 100.0)
    overall_deficit_pct = _r1(float(base["overall_deficit_target_pct_gdp"]) + (total_deficit_delta / gdp) * 100.0)
    interest_to_rev_pct = _r1(
        ((float(base["baseline_interest_bn_egp"]) + interest_delta) / (float(base["revenues_bn_egp"]) + revenue_offset))
        * 100.0
    )

    deficit_gap_pp = overall_deficit_pct - float(base["overall_deficit_target_pct_gdp"])
    fx_val_pp = (inp.fx_pct / 100.0) * 21.5
    years = ["2023/24", "2024/25", "2025/26", "2026/27", "2027/28", "2028/29", "2029/30"]
    baseline_path = [89.2, 85.4, 81.8, 78.0, 74.9, 72.1, 69.5]
    simulated_path = [
        89.2,
        85.4,
        81.8,
        _r1(78.0 + deficit_gap_pp * 0.9 + fx_val_pp * 0.85),
        _r1(74.9 + deficit_gap_pp * 1.45 + fx_val_pp * 0.72),
        _r1(72.1 + deficit_gap_pp * 1.85 + fx_val_pp * 0.60),
        _r1(69.5 + deficit_gap_pp * 2.15 + fx_val_pp * 0.50),
    ]

    fy2627_debt = simulated_path[3]
    if overall_deficit_pct >= 6.2 or fy2627_debt >= 82.0 or primary_surplus_pct < 4.0:
        alert_level = "critical"
        alert_ar = "إنذار مبكر حرج — يتطلب تدخل تحوطي وإعادة تخصيص"
        alert_en = "Critical Early Warning — Hedging & Fiscal Buffers Required"
    elif overall_deficit_pct >= 5.3 or fy2627_debt >= 79.5 or primary_surplus_pct < 4.6:
        alert_level = "elevated"
        alert_ar = "مخاطر متصاعدة — مراجعة مخصصات الفائدة والطاقة"
        alert_en = "Elevated Risk — Monitor Debt Service & Energy Envelope"
    else:
        alert_level = "normal"
        alert_ar = "ضمن النطاق الآمن للموازنة"
        alert_en = "Within Budget Tolerance"

    low_income_pressure = _r1(
        max(
            0.0,
            (wheat_delta / float(base["baseline_wheat_usd_ton"])) * 9.5
            + ((brent_delta / 78.0) * 3.8 if brent_delta > 0 else 0.0)
            + (inp.fx_pct * 0.18 if inp.fx_pct > 0 else 0.0),
        )
    )
    takaful_buffer = _r1(max(0.0, energy_delta * 0.35 + food_delta * 0.65))

    return {
        "inputs": {
            "rate_bps": inp.rate_bps,
            "brent_usd": inp.brent_usd,
            "wheat_usd": inp.wheat_usd,
            "fx_pct": inp.fx_pct,
            "fx_rate": _r1(fx_rate),
        },
        "deltas_bn_egp": {
            "interest": interest_delta,
            "energy": energy_delta,
            "food": food_delta,
            "revenue_offset": revenue_offset,
            "primary_net": primary_net_delta,
            "total_deficit": total_deficit_delta,
        },
        "indicators": {
            "primary_surplus_pct_gdp": primary_surplus_pct,
            "overall_deficit_pct_gdp": overall_deficit_pct,
            "interest_to_revenue_pct": interest_to_rev_pct,
            "debt_fy2627_pct_gdp": fy2627_debt,
            "debt_2030_pct_gdp": simulated_path[6],
            "effective_tbill_yield_pct": _r1(float(base["baseline_tbill_yield_pct"]) + inp.rate_bps / 100.0),
        },
        "trajectory": {
            "years": years,
            "baseline": baseline_path,
            "simulated": simulated_path,
            "ceiling": [92.0, 89.0, 85.0, 81.0, 78.5, 76.0, 73.0],
        },
        "equity": {
            "unmitigated_low_income_pressure_pct": low_income_pressure,
            "recommended_takaful_buffer_bn_egp": takaful_buffer,
        },
        "alert": {
            "level": alert_level,
            "label_ar": alert_ar,
            "label_en": alert_en,
        },
    }
