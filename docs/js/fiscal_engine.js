/**
 * Mizaniya Compass (بوصلة الميزانية) — Quantitative Fiscal & Debt Sustainability Engine
 * Grounded in Egypt MoF FY 2026/2027 Budget Statement, CBE Monetary Policy elasticities,
 * FAO/GASC wheat procurement volumes, and EIA/MoP energy import elasticities.
 */
(function (global) {
  function round1(n) {
    return Math.round(n * 10) / 10;
  }

  function simulateFiscalShock(params) {
    const base = global.MIZANIYA_BASELINE;
    const rateBps = Number(params.rate_bps ?? 0);       // -300 to +400 bps vs 18.0% baseline
    const brentUsd = Number(params.brent_usd ?? 78);     // $60 to $115 / bbl vs $78 baseline
    const wheatUsd = Number(params.wheat_usd ?? 245);    // $210 to $400 / MT vs $245 baseline
    const fxPct = Number(params.fx_pct ?? 0);            // -10% to +20% EGP/USD move

    const gdp = base.gdp_nominal_bn_egp;                 // 20,800 bn EGP
    const fxRate = base.baseline_fx_egp_usd * (1 + fxPct / 100);

    // 1. Interest bill impact: ~58 bn EGP per 100 bps T-bill shock + FX external debt service pass-through
    const interestDeltaRate = (rateBps / 100) * 58.0;
    const interestDeltaFx = (fxPct / 100) * 410.0; // external interest & FX-linked obligations
    const interestDeltaTotal = round1(interestDeltaRate + interestDeltaFx);

    // 2. Petroleum subsidy & energy gap impact: ~4.6 bn EGP per $1 Brent above/below $78 + FX import pass-through
    const brentDelta = brentUsd - base.baseline_brent_usd;
    const energyDeltaPrice = brentDelta * 4.6;
    const energyDeltaFx = (fxPct / 100) * 185.0;
    const energyDeltaTotal = round1(energyDeltaPrice + energyDeltaFx);

    // 3. Food subsidy impact (GASC ~5.5M MT public wheat + veg oil pass-through):
    // ~$25/MT wheat ~ 7.4 bn EGP at baseline FX (0.296 bn EGP per $1/MT scaled by FX)
    const wheatDelta = wheatUsd - base.baseline_wheat_usd_ton;
    const fxRatio = fxRate / base.baseline_fx_egp_usd;
    const foodDeltaPrice = wheatDelta * 0.296 * fxRatio;
    const foodDeltaFx = (fxPct / 100) * 115.0;
    const foodDeltaTotal = round1(foodDeltaPrice + foodDeltaFx);

    // 4. Automatic fiscal stabilizer / revenue offset (higher oil/FX lifts Suez/petroleum tax & VAT slightly)
    const revenueOffset = round1((fxPct > 0 ? fxPct * 4.2 : fxPct * 2.5) + (brentDelta > 0 ? brentDelta * 0.65 : brentDelta * 0.4));

    // Primary spending pressure = energy + food - revenue offset
    const primaryNetDelta = round1(energyDeltaTotal + foodDeltaTotal - revenueOffset);
    const totalDeficitDelta = round1(primaryNetDelta + interestDeltaTotal);

    const simulatedPrimarySurplusPct = round1(base.primary_surplus_target_pct_gdp - (primaryNetDelta / gdp) * 100);
    const simulatedOverallDeficitPct = round1(base.overall_deficit_target_pct_gdp + (totalDeficitDelta / gdp) * 100);
    const simulatedInterestToRevPct = round1(
      ((base.baseline_interest_bn_egp + interestDeltaTotal) / (base.revenues_bn_egp + revenueOffset)) * 100
    );

    // 5. Debt-to-GDP Trajectory FY 2023/24 -> FY 2029/30
    // Realized: 23/24 = 89.2%, 24/25 = 85.4%, 25/26 = 81.8%
    // Baseline MoF path: 26/27 = 78.0%, 27/28 = 74.9%, 28/29 = 72.1%, 29/30 = 69.5%
    const deficitGapPp = simulatedOverallDeficitPct - base.overall_deficit_target_pct_gdp;
    const fxValuationPp = (fxPct / 100) * 21.5; // external debt stock (~27% of public debt) revaluation impact
    const years = ['2023/24', '2024/25', '2025/26', '2026/27', '2027/28', '2028/29', '2029/30'];
    const baselinePath = [89.2, 85.4, 81.8, 78.0, 74.9, 72.1, 69.5];
    const simulatedPath = [
      89.2,
      85.4,
      81.8,
      round1(78.0 + deficitGapPp * 0.9 + fxValuationPp * 0.85),
      round1(74.9 + deficitGapPp * 1.45 + fxValuationPp * 0.72),
      round1(72.1 + deficitGapPp * 1.85 + fxValuationPp * 0.60),
      round1(69.5 + deficitGapPp * 2.15 + fxValuationPp * 0.50)
    ];

    // 6. Early Warning Alert Classification & Distributional Equity Index
    const fy2627Debt = simulatedPath[3];
    let alertLevel = 'normal';
    let alertLabelAr = 'ضمن النطاق الآمن للموازنة';
    let alertLabelEn = 'Within Budget Tolerance';

    if (simulatedOverallDeficitPct >= 6.2 || fy2627Debt >= 82.0 || simulatedPrimarySurplusPct < 4.0) {
      alertLevel = 'critical';
      alertLabelAr = 'إنذار مبكر حرج — يتطلب تدخل تحوطي وإعادة تخصيص';
      alertLabelEn = 'Critical Early Warning — Hedging & Fiscal Buffers Required';
    } else if (simulatedOverallDeficitPct >= 5.3 || fy2627Debt >= 79.5 || simulatedPrimarySurplusPct < 4.6) {
      alertLevel = 'elevated';
      alertLabelAr = 'مخاطر متصاعدة — مراجعة مخصصات الفائدة والطاقة';
      alertLabelEn = 'Elevated Risk — Monitor Debt Service & Energy Envelope';
    }

    // Distributional incidence proxy: bottom quintile welfare impact if unmitigated vs with 35% Takaful recycling
    const unmitigatedLowIncomePressurePct = round1(
      Math.max(0, (wheatDelta / base.baseline_wheat_usd_ton) * 9.5 + (brentDelta > 0 ? (brentDelta / 78) * 3.8 : 0) + (fxPct > 0 ? fxPct * 0.18 : 0))
    );
    const targetedCashCompensationBnEgp = round1(Math.max(0, energyDeltaTotal * 0.35 + foodDeltaTotal * 0.65));

    return {
      inputs: { rate_bps: rateBps, brent_usd: brentUsd, wheat_usd: wheatUsd, fx_pct: fxPct, fx_rate: round1(fxRate) },
      deltas_bn_egp: {
        interest: interestDeltaTotal,
        energy: energyDeltaTotal,
        food: foodDeltaTotal,
        revenue_offset: revenueOffset,
        primary_net: primaryNetDelta,
        total_deficit: totalDeficitDelta
      },
      indicators: {
        primary_surplus_pct_gdp: simulatedPrimarySurplusPct,
        overall_deficit_pct_gdp: simulatedOverallDeficitPct,
        interest_to_revenue_pct: simulatedInterestToRevPct,
        debt_fy2627_pct_gdp: fy2627Debt,
        debt_2030_pct_gdp: simulatedPath[6],
        effective_tbill_yield_pct: round1(base.baseline_tbill_yield_pct + rateBps / 100)
      },
      trajectory: {
        years,
        baseline: baselinePath,
        simulated: simulatedPath,
        ceiling: [92.0, 89.0, 85.0, 81.0, 78.5, 76.0, 73.0]
      },
      equity: {
        unmitigated_low_income_pressure_pct: unmitigatedLowIncomePressurePct,
        recommended_takaful_buffer_bn_egp: targetedCashCompensationBnEgp
      },
      alert: {
        level: alertLevel,
        label_ar: alertLabelAr,
        label_en: alertLabelEn
      }
    };
  }

  global.MizaniyaFiscalEngine = {
    simulateFiscalShock
  };
})(window);
