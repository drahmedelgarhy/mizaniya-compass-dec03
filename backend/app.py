"""FastAPI Application for Mizaniya Compass (بوصلة الميزانية) — DEC-03."""
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Optional

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from backend.fiscal_simulator import ShockInputs, simulate_fiscal_shock
from backend.sandbox_llm import SovereignSandboxClient
from backend.temporal_rag import edit_single_section, generate_report, load_corpus

app = FastAPI(
    title="Mizaniya Compass (بوصلة الميزانية) API",
    description="Sovereign Bilingual Fiscal Policy Intelligence & Early Warning System — Impact Hackathon DEC-03",
    version="1.0.0",
)

DOCS_DIR = Path(__file__).resolve().parent.parent / "docs"
sandbox_client = SovereignSandboxClient()


class ShockPayload(BaseModel):
    rate_bps: int = Field(0, ge=-400, le=500)
    brent_usd: float = Field(78.0, ge=40.0, le=150.0)
    wheat_usd: float = Field(245.0, ge=150.0, le=500.0)
    fx_pct: float = Field(0.0, ge=-20.0, le=40.0)


class ReportGeneratePayload(BaseModel):
    query: str = Field(..., min_length=3)
    query_en: Optional[str] = None
    shock: ShockPayload = ShockPayload()


class SectionEditPayload(BaseModel):
    report: Dict[str, Any]
    section_key: str
    action: str = Field(..., pattern="^(condense|rewrite|regenerate|note)$")
    shock: Optional[ShockPayload] = None
    note_ar: Optional[str] = None
    note_en: Optional[str] = None
    custom_text_ar: Optional[str] = None
    custom_text_en: Optional[str] = None


@app.get("/api/health")
def health() -> Dict[str, Any]:
    corpus = load_corpus()
    return {
        "status": "ok",
        "track": "DEC-03",
        "documents_indexed": len(corpus["documents"]),
        "sandbox": sandbox_client.health_metadata(),
    }


@app.get("/api/corpus")
def get_corpus() -> Dict[str, Any]:
    return load_corpus()


@app.post("/api/simulate")
def simulate(payload: ShockPayload) -> Dict[str, Any]:
    return simulate_fiscal_shock(
        ShockInputs(
            rate_bps=payload.rate_bps,
            brent_usd=payload.brent_usd,
            wheat_usd=payload.wheat_usd,
            fx_pct=payload.fx_pct,
        )
    )


@app.post("/api/report/generate")
def api_generate_report(payload: ReportGeneratePayload) -> Dict[str, Any]:
    return generate_report(
        query=payload.query,
        query_en=payload.query_en,
        shock=payload.shock.model_dump(),
    )


@app.post("/api/report/edit-section")
def api_edit_section(payload: SectionEditPayload) -> Dict[str, Any]:
    try:
        return edit_single_section(
            report=payload.report,
            section_key=payload.section_key,
            action=payload.action,
            new_shock=payload.shock.model_dump() if payload.shock else None,
            note_ar=payload.note_ar,
            note_en=payload.note_en,
            custom_text_ar=payload.custom_text_ar,
            custom_text_en=payload.custom_text_en,
        )
    except (KeyError, ValueError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


if DOCS_DIR.exists():
    app.mount("/", StaticFiles(directory=str(DOCS_DIR), html=True), name="static")
