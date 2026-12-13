"""Build both PDF and PPTX Executive Presentation Decks (< 10 MB) for DEC-03."""
from __future__ import annotations

from pathlib import Path
from playwright.sync_api import sync_playwright
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parent.parent
PRES_DIR = ROOT / "presentation"
ASSETS = PRES_DIR / "assets"
DELIV = ROOT / "deliverables"
DELIV.mkdir(parents=True, exist_ok=True)

PDF_OUT = DELIV / "Mizaniya_Compass_DEC03_Presentation.pdf"
PPTX_OUT = DELIV / "Mizaniya_Compass_DEC03_Presentation.pptx"


def build_pdf() -> None:
    html_uri = (PRES_DIR / "deck.html").as_uri()
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path="/usr/bin/google-chrome", headless=True, args=["--no-sandbox"])
        page = browser.new_page(viewport={"width": 1280, "height": 720})
        page.goto(html_uri, wait_until="networkidle")
        page.wait_for_timeout(800)
        page.pdf(
            path=str(PDF_OUT),
            width="1280px",
            height="720px",
            print_background=True,
            margin={"top": "0px", "right": "0px", "bottom": "0px", "left": "0px"},
        )
        # Render page 1 and page 6 thumbnails to inspect visually
        page.screenshot(path=str(ASSETS / "slide1_preview.png"))
        browser.close()


def _set_bg(slide, rgb: RGBColor) -> None:
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = rgb


def _add_rtl_box(slide, left, top, width, height, text, font_size=16, bold=False, color=RGBColor(22, 30, 43), align=PP_ALIGN.RIGHT):
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    for i, line in enumerate(text.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        run = p.add_run()
        run.text = line
        run.font.name = "IBM Plex Sans Arabic"
        run.font.size = Pt(font_size)
        run.font.bold = bold
        run.font.color.rgb = color
    return tb


def build_pptx() -> None:
    NAVY = RGBColor(15, 37, 68)
    BRASS = RGBColor(168, 124, 51)
    ALABASTER = RGBColor(248, 246, 241)
    WHITE = RGBColor(255, 255, 255)
    INK = RGBColor(22, 30, 43)
    MUTED = RGBColor(82, 94, 112)

    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    def add_header(slide, kicker, title, num):
        _set_bg(slide, ALABASTER)
        _add_rtl_box(slide, Inches(0.6), Inches(0.32), Inches(10.8), Inches(0.35), kicker, font_size=11, bold=True, color=BRASS)
        _add_rtl_box(slide, Inches(0.6), Inches(0.62), Inches(11.4), Inches(0.65), title, font_size=22, bold=True, color=NAVY)
        _add_rtl_box(slide, Inches(0.6), Inches(0.45), Inches(1.2), Inches(0.4), num, font_size=12, bold=True, color=MUTED, align=PP_ALIGN.LEFT)

    # Slide 1: Cover
    s1 = prs.slides.add_slide(blank)
    _set_bg(s1, NAVY)
    _add_rtl_box(s1, Inches(0.9), Inches(1.0), Inches(11.5), Inches(0.5), "مسار بوصلة القرار (DEC-03) · هاكاثون الذكاء الاصطناعي في المالية العامة 2026", font_size=14, bold=True, color=RGBColor(242, 212, 155))
    _add_rtl_box(s1, Inches(0.9), Inches(1.8), Inches(11.5), Inches(1.1), "بوصلة الميزانية | Mizaniya Compass", font_size=40, bold=True, color=WHITE)
    _add_rtl_box(s1, Inches(0.9), Inches(2.95), Inches(11.5), Inches(1.2), "منظومة الذاكرة المؤسسية والتحليل الاقتصادي الموثق والإنذار المبكر لدعم صناعة السياسات والقرارات بوزارة المالية المصرية", font_size=20, color=RGBColor(226, 232, 240))
    _add_rtl_box(s1, Inches(0.9), Inches(5.3), Inches(11.5), Inches(0.9), "11 قسماً رسمياً · 18 مصدراً موثقاً (2023–2026) · توافق عربي/إنجليزي كامل · معمارية ITIDA Sandbox مفتوحة المصدر", font_size=15, bold=True, color=RGBColor(229, 192, 123))

    # Slide 2: Challenge
    s2 = prs.slides.add_slide(blank)
    add_header(s2, "01 · CHALLENGE & INSTITUTIONAL GAP", "التحدي: من البحث التقليدي المتفرق إلى ذاكرة مؤسسية استباقية", "02 / 10")
    _add_rtl_box(
        s2, Inches(0.7), Inches(1.55), Inches(11.9), Inches(5.4),
        "• تبعثر الدراسات والمذكرات التاريخية (2023–2025) يبطئ استدعاءها ومقارنتها بالتطورات الدولية الحالية.\n"
        "• أرقام حرجة (نهاية 2026): التهام فوائد الدين 90.4% من إيرادات الربع الأول 2026/27 (754.6 مليار ج)، وفاتورة الطاقة 470 مليار ج منذ يوليو.\n"
        "• الفرق الجوهري عن محرك البحث التقليدي:\n"
        "   - استرجاع هجين ثنائي اللغة + إعادة ترتيب (Reranker) بأرقام الصفحات وتاريخ الإطلاع.\n"
        "   - مقارنة آلية للتقديرات التاريخية مقابل الأداء الفعلي المحقق 2026.\n"
        "   - محرك مرونة قياسي يحسب الأثر الرقمي والعدالة التوزيعية قبل توليد النص.\n"
        "   - تحرير وإعادة توليد أي قسم منفرداً دون فقد بقية التقرير.",
        font_size=16, color=INK,
    )

    # Slide 3: Solution + Screenshot 1
    s3 = prs.slides.add_slide(blank)
    add_header(s3, "02 · PROPOSED SOLUTION", "الحل المقترح: مذكرات سياسات بـ 11 قسماً وتحرير جزئي دون فقد المحتوى", "03 / 10")
    _add_rtl_box(
        s3, Inches(7.7), Inches(1.55), Inches(5.0), Inches(5.4),
        "• توليد تلقائي لجميع الأقسام الـ 11 الإلزامية وفق Q6/A6.\n"
        "• استجابة ديناميكية لأي تساؤل بحثي جديد (Q12/A12).\n"
        "• شريط تحكم لكل قسم: إعادة صياغة، اختصار، إضافة ملاحظة قيادية، أو إعادة توليد القسم وحده وفق سيناريو المحاكي.\n"
        "• تصدير فوري لمذكرة رسمية قابلة للطباعة أو الاعتماد.",
        font_size=15.5, color=INK,
    )
    if (ASSETS / "screen_report_ar.png").exists():
        s3.shapes.add_picture(str(ASSETS / "screen_report_ar.png"), Inches(0.55), Inches(1.55), width=Inches(6.95))

    # Slide 4: Architecture + Screenshot Corpus
    s4 = prs.slides.add_slide(blank)
    add_header(s4, "03 · SOVEREIGN AI ARCHITECTURE", "الملاءمة الفنية: معمارية سيادية 100% على نماذج ITIDA Sandbox", "04 / 10")
    _add_rtl_box(
        s4, Inches(0.6), Inches(1.4), Inches(12.1), Inches(1.3),
        "1) الفهرسة: Qwen3-Embedding-4B + BM25   |   2) إعادة الترتيب الزمني: Qwen3-Reranker-4B\n"
        "3) المحرك الكمي: معادلات مرونة الموازنة والعدالة التوزيعية   |   4) التوليد السيادي: Qwen3.8-27B (FP8) و Karnak-6B-v1.0",
        font_size=14.5, bold=True, color=NAVY,
    )
    if (ASSETS / "screen_corpus.png").exists():
        s4.shapes.add_picture(str(ASSETS / "screen_corpus.png"), Inches(1.5), Inches(2.65), width=Inches(10.3))

    # Slide 5: Bilingual & Temporal + Screenshot Bilingual
    s5 = prs.slides.add_slide(blank)
    add_header(s5, "04 · TEMPORAL RAG & BILINGUAL PARITY", "الذاكرة الزمنية والتوافق المؤسسي الثنائي بين العربية والإنجليزية", "05 / 10")
    _add_rtl_box(
        s5, Inches(7.7), Inches(1.55), Inches(5.0), Inches(5.4),
        "• رصد انحراف التوقعات عبر الزمن (2023–2026):\n"
        "   - الدين الفعلي: 81.8% مقابل توقع IMF 86.2%.\n"
        "   - النمو الحقيقي: 5.1% مقابل 4.4% توقعاً.\n"
        "   - التضخم الأساسي نوفمبر 2026: 14.3% مقابل 11.5%.\n"
        "• توافق تام بين النسختين العربية والإنجليزية (Q10/A10) عبر 18 مصدراً دولياً ومحلياً.",
        font_size=15.5, color=INK,
    )
    if (ASSETS / "screen_bilingual.png").exists():
        s5.shapes.add_picture(str(ASSETS / "screen_bilingual.png"), Inches(0.55), Inches(1.55), width=Inches(6.95))

    # Slide 6: Simulator + Screenshot Simulator
    s6 = prs.slides.add_slide(blank)
    add_header(s6, "05 · EARLY WARNING & EQUITY", "لوحة الإنذار المبكر ومحاكاة الصدمات + درع العدالة التوزيعية", "06 / 10")
    _add_rtl_box(
        s6, Inches(7.7), Inches(1.55), Inches(5.0), Inches(5.4),
        "• كل +100 نقطة أساس فائدة = +58 مليار ج خدمة دين.\n"
        "• كل +$10/برميل برنت = +46 مليار ج دعم طاقة.\n"
        "• كل +$25/طن قمح = +7.4 مليار ج دعم تمويني.\n"
        "• العدالة التوزيعية: توجيه 35% من وفورات الوقود لتكافل وكرامة يعوّض أفقر 40% من الأسر بكفاءة 2.4x.",
        font_size=15.5, color=INK,
    )
    if (ASSETS / "screen_simulator.png").exists():
        s6.shapes.add_picture(str(ASSETS / "screen_simulator.png"), Inches(0.55), Inches(1.55), width=Inches(6.95))

    # Slide 7: MoF Impact (30%)
    s7 = prs.slides.add_slide(blank)
    add_header(s7, "06 · MINISTRY OF FINANCE IMPACT (30%)", "الأثر المباشر والقابل للقياس على أداء وزارة المالية", "07 / 10")
    _add_rtl_box(
        s7, Inches(0.7), Inches(1.55), Inches(11.9), Inches(5.4),
        "• 95% وفر زمني: خفض دورة إعداد المذكرات التحليلية من 5–7 أيام إلى 15 دقيقة بدقة استشهاد 100%.\n"
        "• 90 يوماً استباقية: إنذار مبكر بمخاطر أسعار القمح والوقود والفائدة عبر العقود الآجلة CBOT وتوقعات EIA.\n"
        "• 4% إلى 7% خفض متوقع في تذبذب فاتورة استيراد السلع الاستراتيجية عبر التوقيت الذكي للتحوط.\n"
        "• 90–120 نقطة أساس وفراً محتملاً في تكلفة التمويل الخارجي عبر بدائل الصكوك الخضراء وسندات الباندا.",
        font_size=17, color=INK,
    )

    # Slide 8: Roadmap
    s8 = prs.slides.add_slide(blank)
    add_header(s8, "07 · EXECUTION ROADMAP", "خطة التنفيذ المتسلسلة (10 يناير – مارس 2027)", "08 / 10")
    _add_rtl_box(
        s8, Inches(0.7), Inches(1.55), Inches(11.9), Inches(5.4),
        "• المرحلة الحالية (ديسمبر 2026): نموذج أولي شغال فعلياً (FastAPI + Web MVP) مفهرس على 18 وثيقة ومختبر آلياً.\n"
        "• المرحلة الثانية (10 يناير – 4 فبراير 2027):\n"
        "   - الأسبوع 1: النشر على ITIDA Sandbox (Qwen3.8-27B FP8 وQwen3-Embedding/Reranker-4B).\n"
        "   - الأسبوع 2: أتمتة سحب البيانات المفتوحة (MoF, CBE, CAPMAS, IMF, World Bank, FAO, EIA).\n"
        "   - الأسبوع 3: ضبط دقيق (QLoRA) لنموذج Karnak-6B على الصياغة المالية المصرية.\n"
        "   - الأسبوع 4: تصدير DOCX/PDF رسمي وإعداد الفيديو التوضيحي والتقرير الفني.\n"
        "• المرحلة الثالثة (28 فبراير – مارس 2027): الإرشاد والتكامل وتطوير UX والعرض الحي أمام اللجنة.",
        font_size=16, color=INK,
    )

    # Slide 9: Team & Sustainability
    s9 = prs.slides.add_slide(blank)
    add_header(s9, "08 · TEAM & SUSTAINABILITY (15%)", "فريق المحترفين (3 أعضاء) وحوكمة الاستدامة والملكية الفكرية", "09 / 10")
    _add_rtl_box(
        s9, Inches(0.7), Inches(1.55), Inches(11.9), Inches(5.4),
        "• عضو 1 — مهندس الذكاء الاصطناعي والأنظمة الموزعة: خطوط RAG الهجينة، Qwen3.8-27B & Karnak-6B، وضبط QLoRA.\n"
        "• عضو 2 — محلل البيانات والسياسات المالية: معايرة مرونات الموازنة والدين، وربط بيانات IMF/WB/FAO/CAPMAS.\n"
        "• عضو 3 — مطور الواجهات وإدارة المنتج: تجربة المستخدم ثنائية اللغة (AR/EN)، الرسوم التفاعلية، والتحرير الجزئي.\n"
        "• الاستدامة: حزمة 100% مفتوحة المصدر دون قيود تراخيص مغلقة، قابلة للاستضافة داخل سحابة الوزارة وفق قانون 151/2020.",
        font_size=16.5, color=INK,
    )

    # Slide 10: Live Links
    s10 = prs.slides.add_slide(blank)
    _set_bg(s10, NAVY)
    _add_rtl_box(s10, Inches(0.9), Inches(1.4), Inches(11.5), Inches(0.9), "جرّب «بوصلة الميزانية | Mizaniya Compass» الآن", font_size=34, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    _add_rtl_box(
        s10, Inches(1.2), Inches(2.9), Inches(10.9), Inches(2.6),
        "العرض التفاعلي الحي (Live Web MVP):\nhttps://drahmedelgarhy.github.io/mizaniya-compass-dec03/\n\n"
        "مستودع الشيفرة والاختبارات (GitHub):\nhttps://github.com/drahmedelgarhy/mizaniya-compass-dec03",
        font_size=18, bold=True, color=RGBColor(229, 192, 123), align=PP_ALIGN.CENTER,
    )
    _add_rtl_box(s10, Inches(0.9), Inches(6.0), Inches(11.5), Inches(0.6), "شكراً للجنة التحكيم — وزارة المالية × وزارة الاتصالات × إيتيدا (DEC-03)", font_size=14, color=RGBColor(203, 213, 225), align=PP_ALIGN.CENTER)

    prs.save(str(PPTX_OUT))


if __name__ == "__main__":
    build_pdf()
    build_pptx()
    for p in (PDF_OUT, PPTX_OUT):
        sz = p.stat().st_size
        print(f"GENERATED: {p.name} ({sz / 1048576:.2f} MB / {sz} bytes)")
        assert 0 < sz < 10485760, f"Size out of limits: {sz}"
