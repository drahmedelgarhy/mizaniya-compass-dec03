/**
 * Mizaniya Compass (بوصلة الميزانية) — UI Controller, SVG Charts & Granular Block Editor
 */
(function () {
  const UI_COPY = {
    ar: {
      brandTitle: 'بوصلة الميزانية | Mizaniya Compass',
      brandSub: 'منظومة الذاكرة المؤسسية والإنذار المبكر لصانع القرار المالي — مسار DEC-03',
      printBtn: 'تصدير مذكرة رسمية (PDF / طباعة)',
      tabReport: 'مذكرة السياسات التفاعلية (11 قسماً)',
      tabSim: 'لوحة الإنذار المبكر ومحاكاة الصدمات',
      tabCorpus: 'الذاكرة المؤسسية وبنية Sandbox',
      queryPlaceholder: 'ابحث أو اطلب مذكرة سياسات جديدة... مثل: أثر ارتفاع اليوريا وأسعار الفائدة على الموازنة والحماية الاجتماعية',
      generateBtn: 'توليد تقرير موثق بالمصادر',
      syncBtn: 'مزامنة الأقسام الكمية مع المحاكي',
      resetBtn: 'استعادة النص المعتمد',
      evTitle: 'الأدلة المسترجعة والمراجع الموثقة',
      evHint: 'اضغط على أي رمز مرجعي داخل التقرير لإبراز الفقرة الأصلية ورقم الصفحة وتاريخ الإطلاع.',
      actRewrite: 'إعادة صياغة',
      actCondense: 'اختصار',
      actEdit: 'تعديل / ملاحظة',
      actRegen: 'إعادة توليد القسم',
      saveEdit: 'حفظ التعديل والملاحظة',
      cancelEdit: 'إلغاء',
      noteLabel: 'ملاحظة المحلل / توجيه لصانع القرار:',
      editTextLabel: 'تعديل نص القسم مباشرة:',
      simTitle: 'مُدخلات محاكي الصدمات المالية',
      simDesc: 'عدّل المتغيرات الكلية لمحاكاة الأثر الفوري على الفائض الأولي، العجز الكلي، مسار الدين 2030، ومخصصات الحماية الاجتماعية.',
      lblRate: 'تغير عائد أذون الخزانة (أساس 18.0%)',
      lblBrent: 'سعر خام برنت العالمي (أساس $78)',
      lblWheat: 'سعر القمح العالمي (أساس $245/طن)',
      lblFx: 'تحرك سعر الصرف (أساس 54.2 ج)',
      scenBase: 'الأساسي (الموازنة)',
      scenMod: 'صدمة متوسطة',
      scenStress: 'اختبار ضغط حاد',
      scenEase: 'تيسير نقدي وتعافٍ',
      c1Title: 'مسار الدين العام للناتج المحلي (2023/24 – 2029/30)',
      c1Sub: 'مقارنة مسار الموازنة المعتمد (69.5% في 2030) بالمسار المحاكى وسقف الإنذار المبكر',
      c2Title: 'تفكيك الأثر المالي للصدمة (مليار جنيه مصري)',
      c2Sub: 'توزيع الضغط على خدمة الدين، دعم الوقود والطاقة، القمح والتموين، والإيرادات التعويضية',
      c3Title: 'مصفوفة انحراف التقديرات التاريخية (2023–2026)',
      c3Sub: 'تقييم دقة توقعات الموازنة وصندوق النقد وEIA وCBE مقابل الأداء الفعلي المحقق',
      thOrg: 'الجهة المصدرة',
      thTitle: 'عنوان الوثيقة',
      thDate: 'النشر / الإطلاع',
      thPages: 'الصفحات',
      thScope: 'النطاق الزمني'
    },
    en: {
      brandTitle: 'Mizaniya Compass | بوصلة الميزانية',
      brandSub: 'Sovereign Institutional Memory & Early Warning System for Egypt MoF — Track DEC-03',
      printBtn: 'Export Official Memo (PDF / Print)',
      tabReport: 'Interactive Policy Brief (11 Sections)',
      tabSim: 'Early Warning & Fiscal Shock Simulator',
      tabCorpus: 'Institutional Corpus & Sovereign Sandbox',
      queryPlaceholder: 'Query or generate a new policy brief... e.g., Impact of urea fertilizer and interest rate shocks on budget & welfare',
      generateBtn: 'Generate Cited Brief',
      syncBtn: 'Sync Quantitative Sections',
      resetBtn: 'Reset Approved Text',
      evTitle: 'Retrieved Evidence & Verified Citations',
      evHint: 'Click any citation badge in the brief to inspect its source passage, page reference, and access date.',
      actRewrite: 'Rewrite Tone',
      actCondense: 'Condense',
      actEdit: 'Edit / Add Note',
      actRegen: 'Regenerate Section',
      saveEdit: 'Save Edit & Note',
      cancelEdit: 'Cancel',
      noteLabel: 'Analyst Note / Leadership Directive:',
      editTextLabel: 'Edit Section Text Directly:',
      simTitle: 'Fiscal Shock Simulator Inputs',
      simDesc: 'Adjust macro shock levers to evaluate real-time impacts on primary surplus, deficit, 2030 debt trajectory, and social buffers.',
      lblRate: 'T-Bill Yield Shift (Base 18.0%)',
      lblBrent: 'Brent Crude Oil (Base $78/bbl)',
      lblWheat: 'Global Wheat Price (Base $245/MT)',
      lblFx: 'FX Rate Shift (Base 54.2 EGP)',
      scenBase: 'Budget Baseline',
      scenMod: 'Moderate Shock',
      scenStress: 'Severe Stress Test',
      scenEase: 'Monetary Easing',
      c1Title: 'Public Debt-to-GDP Trajectory (FY23/24 – FY29/30)',
      c1Sub: 'MoF approved consolidation path (69.5% by 2030) vs. simulated shock path & early-warning ceiling',
      c2Title: 'Fiscal Shock Decomposition (EGP Billion)',
      c2Sub: 'Net budget impact split across debt service, petroleum subsidies, food subsidies, and revenue offsets',
      c3Title: 'Cross-Vintage Forecast Drift Matrix (2023–2026)',
      c3Sub: 'Historical MoF, IMF, EIA, and CBE projections benchmarked against actual realized outturns',
      thOrg: 'Issuing Authority',
      thTitle: 'Document Title',
      thDate: 'Published / Accessed',
      thPages: 'Pages',
      thScope: 'Fiscal Scope'
    }
  };

  const state = {
    lang: 'ar', // 'ar' | 'en' | 'bi'
    activeTab: 'report',
    presetId: 'interest_rates',
    customQuery: '',
    shock: { rate_bps: 150, brent_usd: 78, wheat_usd: 245, fx_pct: 0 },
    report: null,
    editingSection: null,
    highlightedDocId: null
  };

  const el = (id) => document.getElementById(id);

  function showToast(msg) {
    const t = el('toast');
    t.textContent = msg;
    t.classList.add('show');
    clearTimeout(t._timer);
    t._timer = setTimeout(() => t.classList.remove('show'), 2800);
  }

  function isEnMode() {
    return state.lang === 'en';
  }

  function copyObj() {
    return state.lang === 'en' ? UI_COPY.en : UI_COPY.ar;
  }

  function applyDirectionAndLabels() {
    const isLtr = state.lang === 'en';
    document.documentElement.lang = isLtr ? 'en' : 'ar';
    document.documentElement.dir = isLtr ? 'ltr' : 'rtl';

    const c = copyObj();
    el('brandTitle').textContent = c.brandTitle;
    el('brandSub').textContent = c.brandSub;
    el('printReportBtn').textContent = c.printBtn;
    el('tabBtnReport').textContent = c.tabReport;
    el('tabBtnSimulator').textContent = c.tabSim;
    el('tabBtnCorpus').textContent = c.tabCorpus;
    el('customQueryInput').placeholder = c.queryPlaceholder;
    el('generateQueryBtn').textContent = c.generateBtn;
    el('syncAllSectionsBtn').textContent = c.syncBtn;
    el('resetEditsBtn').textContent = c.resetBtn;
    el('evidencePanelTitle').textContent = c.evTitle;
    el('evidencePanelHint').textContent = c.evHint;
    el('simControlsTitle').textContent = c.simTitle;
    el('simControlsDesc').textContent = c.simDesc;
    el('lblRateSlider').textContent = c.lblRate;
    el('lblBrentSlider').textContent = c.lblBrent;
    el('lblWheatSlider').textContent = c.lblWheat;
    el('lblFxSlider').textContent = c.lblFx;
    el('scenBaseBtn').textContent = c.scenBase;
    el('scenModBtn').textContent = c.scenMod;
    el('scenStressBtn').textContent = c.scenStress;
    el('scenEaseBtn').textContent = c.scenEase;
    el('chart1Title').textContent = c.c1Title;
    el('chart1Sub').textContent = c.c1Sub;
    el('chart2Title').textContent = c.c2Title;
    el('chart2Sub').textContent = c.c2Sub;
    el('chart3Title').textContent = c.c3Title;
    el('chart3Sub').textContent = c.c3Sub;
    el('thOrg').textContent = c.thOrg;
    el('thTitle').textContent = c.thTitle;
    el('thDate').textContent = c.thDate;
    el('thPages').textContent = c.thPages;
    el('thScope').textContent = c.thScope;
  }

  function renderPresets() {
    const strip = el('presetStrip');
    strip.innerHTML = '';
    (window.MIZANIYA_PRESETS || []).forEach((p) => {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = `preset-chip ${state.presetId === p.id ? 'active' : ''}`;
      btn.textContent = isEnMode() ? p.title_en : p.title_ar;
      btn.addEventListener('click', () => {
        state.presetId = p.id;
        state.customQuery = '';
        el('customQueryInput').value = '';
        state.shock = { ...p.default_shock };
        syncSlidersToState();
        regenerateFullReport();
      });
      strip.appendChild(btn);
    });
  }

  function syncSlidersToState() {
    el('sliderRateBps').value = state.shock.rate_bps;
    el('sliderBrentUsd').value = state.shock.brent_usd;
    el('sliderWheatUsd').value = state.shock.wheat_usd;
    el('sliderFxPct').value = state.shock.fx_pct;
    updateSliderLabels();
  }

  function updateSliderLabels() {
    const s = state.shock;
    el('valRateSlider').textContent = `${s.rate_bps > 0 ? '+' : ''}${s.rate_bps} bps`;
    el('valBrentSlider').textContent = `$${s.brent_usd} / bbl`;
    el('valWheatSlider').textContent = `$${s.wheat_usd} / MT`;
    el('valFxSlider').textContent = `${s.fx_pct > 0 ? '+' : ''}${s.fx_pct}%`;
  }

  function renderKpisAndAlert(sim) {
    const badge = el('globalAlertBadge');
    badge.className = `alert-badge ${sim.alert.level}`;
    badge.textContent = isEnMode() ? sim.alert.label_en : sim.alert.label_ar;

    const ind = sim.indicators;
    const d = sim.deltas_bn_egp;
    const en = isEnMode();

    const cards = [
      {
        label: en ? 'Primary Surplus (% GDP)' : 'الفائض الأولي (% من الناتج)',
        value: `${ind.primary_surplus_pct_gdp}%`,
        sub: en ? `MoF Target: 5.0% | Primary Net Δ: ${d.primary_net > 0 ? '+' : ''}${d.primary_net}B` : `المستهدف: 5.0% | صافي الأثر: ${d.primary_net > 0 ? '+' : ''}${d.primary_net} مليار ج`,
        cls: ind.primary_surplus_pct_gdp >= 4.8 ? 'pos' : ind.primary_surplus_pct_gdp >= 4.2 ? 'warn' : 'neg'
      },
      {
        label: en ? 'Overall Deficit (% GDP)' : 'العجز الكلي (% من الناتج)',
        value: `${ind.overall_deficit_pct_gdp}%`,
        sub: en ? `Target: 4.9% | Total Shock: ${d.total_deficit > 0 ? '+' : ''}${d.total_deficit}B EGP` : `المستهدف: 4.9% | صدمة العجز: ${d.total_deficit > 0 ? '+' : ''}${d.total_deficit} مليار ج`,
        cls: ind.overall_deficit_pct_gdp <= 5.1 ? 'pos' : ind.overall_deficit_pct_gdp <= 6.0 ? 'warn' : 'neg'
      },
      {
        label: en ? 'Interest / Revenue Ratio' : 'نسبة الفوائد للإيرادات',
        value: `${ind.interest_to_revenue_pct}%`,
        sub: en ? `T-Bill Yield: ${ind.effective_tbill_yield_pct}% (Q1 Actual: 90.4%)` : `العائد الفعلي: ${ind.effective_tbill_yield_pct}% (الربع الأول: 90.4%)`,
        cls: ind.interest_to_revenue_pct <= 60 ? 'pos' : ind.interest_to_revenue_pct <= 66 ? 'warn' : 'neg'
      },
      {
        label: en ? 'Public Debt FY26/27 (% GDP)' : 'الدين العام 2026/27 (% ناتج)',
        value: `${ind.debt_fy2627_pct_gdp}%`,
        sub: en ? `FY25/26 Actual: 81.8% | Target: 78.0%` : `فعلي 2025/26: 81.8% | المستهدف: 78.0%`,
        cls: ind.debt_fy2627_pct_gdp <= 78.5 ? 'pos' : ind.debt_fy2627_pct_gdp <= 81.0 ? 'warn' : 'neg'
      },
      {
        label: en ? '2030 Debt Trajectory' : 'مسار الدين 2030 (% ناتج)',
        value: `${ind.debt_2030_pct_gdp}%`,
        sub: en ? `2030 Rule Target: 69.5% | FX: ${sim.inputs.fx_rate} EGP` : `سقف 2030 المستهدف: 69.5% | الصرف: ${sim.inputs.fx_rate} ج`,
        cls: ind.debt_2030_pct_gdp <= 70.5 ? 'pos' : ind.debt_2030_pct_gdp <= 74.0 ? 'warn' : 'neg'
      }
    ];

    el('kpiRibbon').innerHTML = cards
      .map(
        (c) => `
      <div class="kpi-card">
        <div class="kpi-label">${c.label}</div>
        <div class="kpi-value num">${c.value}</div>
        <div class="kpi-sub ${c.cls}">${c.sub}</div>
      </div>`
      )
      .join('');

    el('equitySummaryBox').innerHTML = en
      ? `<strong>Distributional Equity Shield:</strong> Unmitigated low-income household budget pressure is <strong>+${sim.equity.unmitigated_low_income_pressure_pct}%</strong>. Ring-fencing <strong>EGP ${sim.equity.recommended_takaful_buffer_bn_egp}B</strong> into targeted Takaful cash transfers neutralizes bottom-40% welfare loss.`
      : `<strong>درع العدالة التوزيعية:</strong> الضغط غير المخفف على أفقر شريحة يبلغ <strong>+${sim.equity.unmitigated_low_income_pressure_pct}%</strong>. توجيه حزمة <strong>${sim.equity.recommended_takaful_buffer_bn_egp} مليار جنيه</strong> ضمن «تكافل وكرامة» يحمي أفقر 40% من الأسر بالكامل.`;
  }

  function renderReport() {
    const r = state.report;
    if (!r) return;
    const c = copyObj();
    const en = isEnMode();

    el('reportMetaBanner').innerHTML = en
      ? `Report ID: <strong class="mono">${r.report_id}</strong> · Sections: <strong>11/11 Official DEC-03</strong> · Sources Retrieved: <strong>${r.retrieved.length}</strong> · Accessed: <span class="mono">${r.generated_at}</span>`
      : `رقم المذكرة: <strong class="mono">${r.report_id}</strong> · التغطية: <strong>11 / 11 قسماً رسمياً</strong> · المصادر المسترجعة: <strong>${r.retrieved.length}</strong> · تاريخ الإطلاع: <span class="mono">${r.generated_at}</span>`;

    const container = el('sectionsContainer');
    container.innerHTML = '';

    r.section_order.forEach((key) => {
      const sec = r.sections[key];
      const card = document.createElement('article');
      card.className = 'section-card';
      card.id = `sec-card-${key}`;

      const headingText = state.lang === 'bi'
        ? `${sec.title_ar} — ${sec.title_en}`
        : en ? sec.title_en : sec.title_ar;

      let bodyHtml = '';
      if (state.lang === 'bi') {
        bodyHtml = `
          <div class="bilingual-split">
            <div class="bilingual-pane rtl">
              <span class="pane-tag">النسخة العربية الرسمية</span>
              ${escapeHtml(sec.active_ar)}
            </div>
            <div class="bilingual-pane ltr">
              <span class="pane-tag">Official English Counterpart</span>
              ${escapeHtml(sec.active_en)}
            </div>
          </div>`;
      } else {
        bodyHtml = `<div class="sec-body">${escapeHtml(en ? sec.active_en : sec.active_ar)}</div>`;
      }

      const noteVal = en ? sec.note_en || sec.note_ar : sec.note_ar || sec.note_en;
      const noteHtml = noteVal
        ? `<div class="analyst-note-box"><strong>${c.noteLabel}</strong> ${escapeHtml(noteVal)}</div>`
        : '';

      const citationsHtml = (sec.citations || [])
        .map(
          (cid) =>
            `<button type="button" class="cite-btn ${state.highlightedDocId === cid ? 'active' : ''}" data-cite="${cid}">${cid}</button>`
        )
        .join('');

      let editDrawerHtml = '';
      if (state.editingSection === key) {
        const currentText = en ? sec.active_en : sec.active_ar;
        const currentNote = en ? sec.note_en : sec.note_ar;
        editDrawerHtml = `
          <div class="edit-drawer">
            <label style="display:block;font-size:0.82rem;font-weight:700;margin-bottom:4px;">${c.editTextLabel}</label>
            <textarea id="editText-${key}">${escapeHtml(currentText)}</textarea>
            <label style="display:block;font-size:0.82rem;font-weight:700;margin-bottom:4px;">${c.noteLabel}</label>
            <textarea id="editNote-${key}" style="min-height:56px;">${escapeHtml(currentNote || '')}</textarea>
            <div style="display:flex;gap:8px;">
              <button type="button" class="btn btn-primary btn-sm" data-action="save-edit" data-key="${key}">${c.saveEdit}</button>
              <button type="button" class="btn btn-sm" data-action="cancel-edit" data-key="${key}">${c.cancelEdit}</button>
            </div>
          </div>`;
      }

      card.innerHTML = `
        <div class="section-header">
          <div class="section-title-group">
            <span class="sec-num">${sec.num}</span>
            <h3 class="sec-title">${escapeHtml(headingText)}</h3>
          </div>
          <div class="sec-actions">
            <button type="button" class="btn btn-sm" data-action="rewrite" data-key="${key}">${c.actRewrite}</button>
            <button type="button" class="btn btn-sm" data-action="condense" data-key="${key}">${c.actCondense}</button>
            <button type="button" class="btn btn-sm" data-action="edit" data-key="${key}">${c.actEdit}</button>
            <button type="button" class="btn btn-sm btn-brass" data-action="regen" data-key="${key}">${c.actRegen}</button>
          </div>
        </div>
        ${bodyHtml}
        ${noteHtml}
        ${editDrawerHtml}
        <div class="citation-row">${citationsHtml}</div>
      `;

      container.appendChild(card);
    });

    renderEvidenceSidebar(r.retrieved);
  }

  function renderEvidenceSidebar(retrieved) {
    const list = el('evidenceList');
    const en = isEnMode();
    list.innerHTML = '';

    retrieved.forEach((item) => {
      const doc = item.doc;
      const div = document.createElement('div');
      div.className = `evidence-item ${state.highlightedDocId === doc.id ? 'highlighted' : ''}`;
      div.id = `ev-${doc.id}`;
      const passage = en ? (doc.passages_en || [])[0] : (doc.passages_ar || [])[0];
      div.innerHTML = `
        <div class="ev-head">
          <span class="ev-id">${doc.id}</span>
          <span class="ev-meta">${doc.page_ref} · ${doc.pub_date}</span>
        </div>
        <div class="ev-title">${escapeHtml(en ? doc.title_en : doc.title_ar)}</div>
        <p class="ev-excerpt">${escapeHtml(passage || '')}</p>
        <div class="ev-meta" style="margin-top:6px;">${escapeHtml(doc.source_org)} · ${en ? 'Accessed' : 'تاريخ الإطلاع'}: ${doc.access_date}</div>
      `;
      list.appendChild(div);
    });
  }

  function renderCharts(sim) {
    renderDebtTrajectorySvg(sim);
    renderImpactBreakdownSvg(sim);
    renderHistoricalDriftSvg();
  }

  function renderDebtTrajectorySvg(sim) {
    const host = el('chartDebtSvgHost');
    const en = isEnMode();
    const years = sim.trajectory.years;
    const base = sim.trajectory.baseline;
    const simPath = sim.trajectory.simulated;
    const ceil = sim.trajectory.ceiling;

    const W = 760, H = 250, padL = 56, padR = 28, padT = 22, padB = 36;
    const plotW = W - padL - padR;
    const plotH = H - padT - padB;
    const minY = 58, maxY = 96;

    const x = (i) => padL + (i / (years.length - 1)) * plotW;
    const y = (v) => padT + ((maxY - Math.max(minY, Math.min(maxY, v))) / (maxY - minY)) * plotH;
    const toPts = (arr) => arr.map((v, i) => `${x(i).toFixed(1)},${y(v).toFixed(1)}`).join(' ');

    const gridLines = [60, 70, 80, 90].map((v) => `
      <line x1="${padL}" y1="${y(v)}" x2="${W - padR}" y2="${y(v)}" stroke="#E4DFD3" stroke-dasharray="3,3" />
      <text x="${padL - 8}" y="${y(v) + 4}" text-anchor="end" direction="ltr" font-size="11" fill="#525E70" font-family="IBM Plex Mono">${v}%</text>
    `).join('');

    const xLabels = years.map((yr, i) => `
      <text x="${x(i)}" y="${H - 10}" text-anchor="middle" direction="ltr" font-size="11" fill="#525E70" font-family="IBM Plex Mono">${yr}</text>
    `).join('');

    const simColor = sim.alert.level === 'critical' ? '#B42318' : '#A87C33';
    const dotsSim = simPath.map((v, i) => `
      <circle cx="${x(i)}" cy="${y(v)}" r="4.5" fill="${simColor}" stroke="#FFFFFF" stroke-width="1.5" />
      <text x="${x(i)}" y="${y(v) - 9}" text-anchor="middle" direction="ltr" font-size="10.5" font-weight="700" fill="#0F2544" font-family="IBM Plex Mono">${v}%</text>
    `).join('');

    const legendHtml = `
      <div style="display:flex; gap:18px; flex-wrap:wrap; margin-bottom:8px; font-size:0.8rem; color:var(--ink);">
        <span style="display:inline-flex; align-items:center; gap:6px;"><i style="display:inline-block; width:14px; height:3px; background:#0F2544;"></i> ${en ? 'MoF Baseline (69.5% by 2030)' : 'مسار الموازنة المعتمد (69.5% في 2030)'}</span>
        <span style="display:inline-flex; align-items:center; gap:6px;"><i style="display:inline-block; width:14px; height:3px; background:${simColor};"></i> ${en ? 'Simulated Shock Path' : 'المسار المحاكى بالصدمة'}</span>
        <span style="display:inline-flex; align-items:center; gap:6px;"><i style="display:inline-block; width:14px; height:0; border-top:2px dashed #B42318;"></i> ${en ? 'Early-Warning Ceiling' : 'سقف الإنذار المبكر'}</span>
      </div>`;

    host.innerHTML = `${legendHtml}
      <svg viewBox="0 0 ${W} ${H}" dir="ltr" class="chart-svg" role="img" aria-label="Debt to GDP trajectory chart">
        ${gridLines}
        <polyline fill="none" stroke="#B42318" stroke-width="1.8" stroke-dasharray="6,4" points="${toPts(ceil)}" />
        <polyline fill="none" stroke="#0F2544" stroke-width="2.5" points="${toPts(base)}" />
        <polyline fill="none" stroke="${simColor}" stroke-width="3" points="${toPts(simPath)}" />
        ${dotsSim}
        ${xLabels}
      </svg>`;
  }

  function renderImpactBreakdownSvg(sim) {
    const host = el('chartImpactSvgHost');
    const en = isEnMode();
    const d = sim.deltas_bn_egp;
    const rows = [
      { label: en ? 'Debt Service Δ' : 'أعباء خدمة الدين', val: d.interest },
      { label: en ? 'Energy & Fuel Δ' : 'دعم الطاقة والوقود', val: d.energy },
      { label: en ? 'Wheat & Food Δ' : 'دعم القمح والتموين', val: d.food },
      { label: en ? 'Revenue Stabilizer' : 'حصيلة إيرادية تعويضية', val: -d.revenue_offset },
      { label: en ? 'Net Deficit Impact' : 'صافي الأثر على العجز الكلي', val: d.total_deficit }
    ];

    const W = 760, H = 216, padL = 185, padR = 78, rowH = 36, topY = 18;
    const maxAbs = Math.max(80, ...rows.map((r) => Math.abs(r.val)));
    const midX = padL + (W - padL - padR) / 2;
    const halfW = (W - padL - padR) / 2 - 42;

    const bars = rows.map((r, idx) => {
      const yPos = topY + idx * rowH;
      const barW = (Math.abs(r.val) / maxAbs) * halfW;
      const isCost = r.val >= 0;
      const xStart = isCost ? midX : midX - barW;
      const color = idx === 4 ? (isCost ? '#0F2544' : '#1E6F50') : isCost ? '#B42318' : '#1E6F50';
      const signText = `${r.val > 0 ? '+' : ''}${r.val}B EGP`;
      const textX = isCost ? xStart + barW + 8 : xStart - 8;
      const textAnchor = isCost ? 'start' : 'end';
      return `
        <text x="${padL - 14}" y="${yPos + 17}" text-anchor="end" direction="${en ? 'ltr' : 'rtl'}" font-size="12" font-weight="600" fill="#161E2B" font-family="IBM Plex Sans Arabic, IBM Plex Sans">${r.label}</text>
        <rect x="${xStart}" y="${yPos + 4}" width="${Math.max(3, barW)}" height="18" rx="3" fill="${color}" />
        <text x="${textX}" y="${yPos + 17}" text-anchor="${textAnchor}" direction="ltr" font-size="11" font-weight="700" fill="${color}" font-family="IBM Plex Mono">${signText}</text>
      `;
    }).join('');

    host.innerHTML = `
      <svg viewBox="0 0 ${W} ${H}" dir="ltr" class="chart-svg" role="img" aria-label="Fiscal impact decomposition chart">
        <line x1="${midX}" y1="10" x2="${midX}" y2="${H - 12}" stroke="#CEC6B4" stroke-width="1.5" />
        ${bars}
      </svg>`;
  }

  function renderHistoricalDriftSvg() {
    const host = el('chartDriftSvgHost');
    const en = isEnMode();
    const items = window.MIZANIYA_DRIFT || [];
    const W = 760, rowH = 34, topY = 14, padL = 220, padR = 110;
    const H = topY + items.length * rowH + 12;
    const barMax = W - padL - padR;

    const rows = items.map((m, idx) => {
      const yPos = topY + idx * rowH;
      const scaleMax = Math.max(m.forecast, m.actual) * 1.12;
      const wF = (m.forecast / scaleMax) * barMax;
      const wA = (m.actual / scaleMax) * barMax;
      return `
        <text x="${padL - 14}" y="${yPos + 18}" text-anchor="end" direction="${en ? 'ltr' : 'rtl'}" font-size="11.5" font-weight="600" fill="#161E2B" font-family="IBM Plex Sans Arabic, IBM Plex Sans">${en ? m.metric_en : m.metric_ar}</text>
        <rect x="${padL}" y="${yPos + 3}" width="${wF}" height="9" rx="2" fill="#94A3B8" />
        <rect x="${padL}" y="${yPos + 15}" width="${wA}" height="10" rx="2" fill="#0F2544" />
        <text x="${padL + Math.max(wF, wA) + 10}" y="${yPos + 18}" text-anchor="start" direction="ltr" font-size="10.5" font-family="IBM Plex Mono" fill="#525E70">${m.forecast} -> ${m.actual}${m.unit}</text>
      `;
    }).join('');

    const legendHtml = `
      <div style="display:flex; gap:18px; flex-wrap:wrap; margin-bottom:8px; font-size:0.8rem; color:var(--ink);">
        <span style="display:inline-flex; align-items:center; gap:6px;"><i style="display:inline-block; width:12px; height:9px; background:#94A3B8; border-radius:2px;"></i> ${en ? 'Historical Forecast (2023–2025)' : 'التقدير التاريخي السابق'}</span>
        <span style="display:inline-flex; align-items:center; gap:6px;"><i style="display:inline-block; width:12px; height:9px; background:#0F2544; border-radius:2px;"></i> ${en ? 'Realized Outturn (2026)' : 'الأداء الفعلي المحقق 2026'}</span>
      </div>`;

    host.innerHTML = `${legendHtml}
      <svg viewBox="0 0 ${W} ${H}" dir="ltr" class="chart-svg" role="img" aria-label="Historical forecast drift chart">
        ${rows}
      </svg>`;
  }

  function renderCorpusTable() {
    const tbody = el('corpusTableBody');
    const en = isEnMode();
    tbody.innerHTML = (window.MIZANIYA_DOCUMENTS || [])
      .map(
        (d) => `
      <tr>
        <td class="mono" style="font-weight:700; color:var(--navy); white-space:nowrap;">${d.id}</td>
        <td>
          <span class="tag-pill ${d.source_type === 'local_official' ? 'local' : ''}">${escapeHtml(d.source_org)}</span>
        </td>
        <td><strong>${escapeHtml(en ? d.title_en : d.title_ar)}</strong></td>
        <td class="mono" style="white-space:nowrap;">${d.pub_date}<br/><span style="color:var(--muted); font-size:0.75rem;">${d.access_date}</span></td>
        <td class="mono" style="white-space:nowrap;">${escapeHtml(d.page_ref)}</td>
        <td class="mono" style="white-space:nowrap;">${escapeHtml(d.fiscal_period)}</td>
      </tr>`
      )
      .join('');
  }

  function regenerateFullReport() {
    const preset = (window.MIZANIYA_PRESETS || []).find((p) => p.id === state.presetId);
    const query = state.customQuery || (preset ? preset.query_ar : '');
    state.report = window.MizaniyaRagEngine.generatePolicyReport({
      presetId: state.customQuery ? 'custom' : state.presetId,
      query,
      queryEn: state.customQuery ? `Custom Fiscal Policy Brief: ${state.customQuery}` : preset?.title_en,
      shock: state.shock
    });
    state.editingSection = null;
    state.highlightedDocId = state.report.retrieved[0]?.doc?.id || null;
    renderAll();
  }

  function renderAll() {
    applyDirectionAndLabels();
    renderPresets();
    const sim = window.MizaniyaFiscalEngine.simulateFiscalShock(state.shock);
    renderKpisAndAlert(sim);
    renderReport();
    renderCharts(sim);
    renderCorpusTable();
  }

  function escapeHtml(str) {
    return String(str || '')
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }

  function bindEvents() {
    // Language segmented buttons
    ['langArBtn', 'langEnBtn', 'langBiBtn'].forEach((id) => {
      el(id).addEventListener('click', (e) => {
        document.querySelectorAll('.seg-btn').forEach((b) => b.classList.remove('active'));
        e.currentTarget.classList.add('active');
        state.lang = e.currentTarget.dataset.lang;
        renderAll();
      });
    });

    // Tab navigation
    document.querySelectorAll('.tab-btn').forEach((btn) => {
      btn.addEventListener('click', (e) => {
        const target = e.currentTarget.dataset.tab;
        state.activeTab = target;
        document.querySelectorAll('.tab-btn').forEach((b) => b.classList.remove('active'));
        e.currentTarget.classList.add('active');
        el('tabReport').classList.toggle('active', target === 'report');
        el('tabSimulator').classList.toggle('active', target === 'simulator');
        el('tabCorpus').classList.toggle('active', target === 'corpus');
      });
    });

    // Print / PDF
    el('printReportBtn').addEventListener('click', () => window.print());

    // Custom query submit
    el('policyQueryForm').addEventListener('submit', (e) => {
      e.preventDefault();
      const q = el('customQueryInput').value.trim();
      if (!q) return;
      state.customQuery = q;
      state.presetId = 'custom';
      regenerateFullReport();
      showToast(isEnMode() ? 'Generated 11-section cited brief for custom query.' : 'تم توليد تقرير موثق بـ 11 قسماً لاستفسارك المخصص.');
    });

    // Sync quantitative sections without losing user's manual notes on other sections
    el('syncAllSectionsBtn').addEventListener('click', () => {
      if (!state.report) return;
      ['executive_summary', 'fiscal_implications', 'scenarios', 'risks_opportunities', 'recommendations'].forEach((k) => {
        window.MizaniyaRagEngine.updateSingleSection(state.report, k, 'regenerate', state.shock);
      });
      renderAll();
      showToast(isEnMode() ? 'Synced quantitative sections with live simulator.' : 'تمت مزامنة الأقسام الكمية مع مدخلات المحاكي دون مساس بملاحظاتك.');
    });

    el('resetEditsBtn').addEventListener('click', () => {
      regenerateFullReport();
      showToast(isEnMode() ? 'Restored official baseline report.' : 'تمت استعادة الصياغة الرسمية المعتمدة.');
    });

    // Event delegation on report sections (granular rewrite / condense / edit / regenerate / citation click)
    el('sectionsContainer').addEventListener('click', (e) => {
      const citeBtn = e.target.closest('[data-cite]');
      if (citeBtn) {
        const cid = citeBtn.dataset.cite;
        state.highlightedDocId = cid;
        renderReport();
        const targetEv = el(`ev-${cid}`);
        if (targetEv) targetEv.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
        return;
      }

      const actBtn = e.target.closest('[data-action]');
      if (!actBtn) return;
      const action = actBtn.dataset.action;
      const key = actBtn.dataset.key;

      if (action === 'rewrite') {
        window.MizaniyaRagEngine.updateSingleSection(state.report, key, 'rewrite', state.shock);
        renderReport();
        showToast(isEnMode() ? `Rewrote section ${key} only.` : `تمت إعادة صياغة القسم (${key}) فقط دون تغيير بقية التقرير.`);
      } else if (action === 'condense') {
        window.MizaniyaRagEngine.updateSingleSection(state.report, key, 'condense', state.shock);
        renderReport();
        showToast(isEnMode() ? `Condensed section ${key}.` : `تم اختصار القسم (${key}) في نقاط تنفيذية مركزة.`);
      } else if (action === 'regen') {
        window.MizaniyaRagEngine.updateSingleSection(state.report, key, 'regenerate', state.shock);
        renderReport();
        showToast(isEnMode() ? `Regenerated section ${key} from active simulator.` : `تمت إعادة توليد القسم (${key}) وفق السيناريو النشط دون فقد باقي الأقسام.`);
      } else if (action === 'edit') {
        state.editingSection = state.editingSection === key ? null : key;
        renderReport();
      } else if (action === 'cancel-edit') {
        state.editingSection = null;
        renderReport();
      } else if (action === 'save-edit') {
        const txt = el(`editText-${key}`)?.value ?? '';
        const note = el(`editNote-${key}`)?.value ?? '';
        const payload = isEnMode() ? { text_en: txt, note_en: note } : { text_ar: txt, note_ar: note };
        window.MizaniyaRagEngine.updateSingleSection(state.report, key, 'save_edit', state.shock, payload);
        state.editingSection = null;
        renderReport();
        showToast(isEnMode() ? 'Saved section edits & analyst note.' : 'تم حفظ التعديل وملاحظة المحلل بنجاح.');
      }
    });

    // Simulator sliders
    const onSliderChange = () => {
      state.shock.rate_bps = Number(el('sliderRateBps').value);
      state.shock.brent_usd = Number(el('sliderBrentUsd').value);
      state.shock.wheat_usd = Number(el('sliderWheatUsd').value);
      state.shock.fx_pct = Number(el('sliderFxPct').value);
      updateSliderLabels();
      const sim = window.MizaniyaFiscalEngine.simulateFiscalShock(state.shock);
      renderKpisAndAlert(sim);
      renderCharts(sim);
    };

    ['sliderRateBps', 'sliderBrentUsd', 'sliderWheatUsd', 'sliderFxPct'].forEach((id) => {
      el(id).addEventListener('input', onSliderChange);
    });

    // Scenario quick buttons
    el('scenBaseBtn').addEventListener('click', () => applyPresetShock({ rate_bps: 0, brent_usd: 78, wheat_usd: 245, fx_pct: 0 }));
    el('scenModBtn').addEventListener('click', () => applyPresetShock({ rate_bps: 150, brent_usd: 92, wheat_usd: 280, fx_pct: 5 }));
    el('scenStressBtn').addEventListener('click', () => applyPresetShock({ rate_bps: 300, brent_usd: 108, wheat_usd: 335, fx_pct: 12 }));
    el('scenEaseBtn').addEventListener('click', () => applyPresetShock({ rate_bps: -200, brent_usd: 70, wheat_usd: 225, fx_pct: -2 }));
  }

  function applyPresetShock(shockObj) {
    state.shock = { ...shockObj };
    syncSlidersToState();
    const sim = window.MizaniyaFiscalEngine.simulateFiscalShock(state.shock);
    renderKpisAndAlert(sim);
    renderCharts(sim);
    showToast(isEnMode() ? 'Updated simulator scenario.' : 'تم تطبيق السيناريو وتحديث لوحة الإنذار المبكر.');
  }

  // Initialize
  bindEvents();
  syncSlidersToState();
  regenerateFullReport();
})();
