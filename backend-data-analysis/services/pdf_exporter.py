import os
import base64
import io
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    Image, HRFlowable, PageBreak
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# ── Türkçe karakter desteği için Windows sistem fontlarını kaydet ─────────────
_FONTS_DIR = r"C:\Windows\Fonts"

def _register_fonts():
    try:
        pdfmetrics.registerFont(TTFont('ReportArial',      os.path.join(_FONTS_DIR, 'arial.ttf')))
        pdfmetrics.registerFont(TTFont('ReportArial-Bold', os.path.join(_FONTS_DIR, 'arialbd.ttf')))
        pdfmetrics.registerFont(TTFont('ReportMono',       os.path.join(_FONTS_DIR, 'cour.ttf')))
        pdfmetrics.registerFont(TTFont('ReportMono-Bold',  os.path.join(_FONTS_DIR, 'courbd.ttf')))
        return 'ReportArial', 'ReportArial-Bold', 'ReportMono'
    except Exception:
        # Fallback: sistem fontu yoksa Helvetica (Türkçe bozuk ama çökmez)
        return 'Helvetica', 'Helvetica-Bold', 'Courier'

FONT_NORMAL, FONT_BOLD, FONT_MONO = _register_fonts()

# ── Çeviriler ──────────────────────────────────────────────────────────────────
TRANSLATIONS = {
    'tr': {
        'report_title':        'Veri Analizi Raporu',
        'file_label':          'Dosya',
        'created_label':       'Oluşturulma',
        'dataset_summary':     'Veri Seti Özeti',
        'metric':              'Metrik',
        'value':               'Değer',
        'total_rows':          'Toplam Satır',
        'total_cols':          'Toplam Sütun',
        'numeric_cols':        'Sayısal Sütunlar',
        'categorical_cols':    'Kategorik Sütunlar',
        'total_missing':       'Toplam Eksik Değer',
        'desc_stats':          'Tanımlayıcı İstatistikler',
        'col_header':          'Sütun',
        'mean':                'Ort.',
        'std':                 'Std.',
        'min':                 'Min',
        'q25':                 'Q25',
        'median':              'Medyan',
        'q75':                 'Q75',
        'max':                 'Max',
        'skewness':            'Çarpıklık',
        'outlier_title':       'Aykırı Değer Tespiti',
        'iqr_count':           'IQR Sayısı',
        'iqr_pct':             'IQR %',
        'zscore_count':        'Z-score Sayısı',
        'zscore_pct':          'Z-score %',
        'lower_bound':         'Alt Sınır',
        'upper_bound':         'Üst Sınır',
        'charts_title':        'Grafikler',
        'missing_chart':       'Eksik Değer Analizi',
        'corr_chart':          'Korelasyon Isı Haritası',
        'box_chart':           'Kutu Grafiği',
        'scatter_chart':       'Dağılım Grafiği (Scatter)',
        'hist_section':        'Dağılım Grafikleri (Histogram)',
        'footer':              'Veri Analizi Platformu — Flask + React + Pandas',
    },
    'en': {
        'report_title':        'Data Analysis Report',
        'file_label':          'File',
        'created_label':       'Generated',
        'dataset_summary':     'Dataset Summary',
        'metric':              'Metric',
        'value':               'Value',
        'total_rows':          'Total Rows',
        'total_cols':          'Total Columns',
        'numeric_cols':        'Numeric Columns',
        'categorical_cols':    'Categorical Columns',
        'total_missing':       'Total Missing Values',
        'desc_stats':          'Descriptive Statistics',
        'col_header':          'Column',
        'mean':                'Mean',
        'std':                 'Std.',
        'min':                 'Min',
        'q25':                 'Q25',
        'median':              'Median',
        'q75':                 'Q75',
        'max':                 'Max',
        'skewness':            'Skewness',
        'outlier_title':       'Outlier Detection',
        'iqr_count':           'IQR Count',
        'iqr_pct':             'IQR %',
        'zscore_count':        'Z-score Count',
        'zscore_pct':          'Z-score %',
        'lower_bound':         'Lower Bound',
        'upper_bound':         'Upper Bound',
        'charts_title':        'Charts',
        'missing_chart':       'Missing Value Analysis',
        'corr_chart':          'Correlation Heatmap',
        'box_chart':           'Box Plot',
        'scatter_chart':       'Scatter Plot',
        'hist_section':        'Distribution Charts (Histogram)',
        'footer':              'Data Analysis Platform — Flask + React + Pandas',
    },
}

PAGE_W, PAGE_H = A4
MARGIN = 2 * cm


def _base64_to_image(b64_str: str, width: float = 16 * cm) -> Image:
    if b64_str.startswith('data:image'):
        b64_str = b64_str.split(',', 1)[1]
    img_data = base64.b64decode(b64_str)
    img_buf = io.BytesIO(img_data)
    img = Image(img_buf)
    aspect = img.imageHeight / img.imageWidth
    img.drawWidth = width
    img.drawHeight = width * aspect
    return img


def _styles():
    styles = getSampleStyleSheet()
    custom = {
        'title': ParagraphStyle(
            'ReportTitle', parent=styles['Title'],
            fontSize=22, textColor=colors.HexColor('#1a1a2e'),
            spaceAfter=6, fontName=FONT_BOLD
        ),
        'subtitle': ParagraphStyle(
            'Subtitle', parent=styles['Normal'],
            fontSize=11, textColor=colors.HexColor('#4a4a6a'),
            spaceAfter=12, fontName=FONT_NORMAL, leading=16
        ),
        'h1': ParagraphStyle(
            'H1', parent=styles['Heading1'],
            fontSize=14, textColor=colors.HexColor('#16213e'),
            spaceBefore=14, spaceAfter=6,
            fontName=FONT_BOLD
        ),
        'h2': ParagraphStyle(
            'H2', parent=styles['Heading2'],
            fontSize=11, textColor=colors.HexColor('#0f3460'),
            spaceBefore=10, spaceAfter=4,
            fontName=FONT_BOLD
        ),
        'body': ParagraphStyle(
            'Body', parent=styles['Normal'],
            fontSize=9, leading=14,
            textColor=colors.HexColor('#333333'),
            fontName=FONT_NORMAL
        ),
        'caption': ParagraphStyle(
            'Caption', parent=styles['Normal'],
            fontSize=8, textColor=colors.grey,
            alignment=1, fontName=FONT_NORMAL
        ),
    }
    return custom


def _summary_table(summary: dict, t: dict, style_map: dict) -> list:
    elements = []
    elements.append(Paragraph(t['dataset_summary'], style_map['h1']))
    elements.append(HRFlowable(width='100%', thickness=1, color=colors.HexColor('#16213e')))
    elements.append(Spacer(1, 0.3 * cm))

    data = [
        [t['metric'], t['value']],
        [t['total_rows'],  f"{summary.get('row_count', '-'):,}"],
        [t['total_cols'],  str(summary.get('column_count', '-'))],
        [t['numeric_cols'],     ', '.join(summary.get('numeric_columns', [])) or '-'],
        [t['categorical_cols'], ', '.join(summary.get('categorical_columns', [])) or '-'],
    ]
    missing = summary.get('missing_values', {})
    data.append([t['total_missing'], str(sum(v for v in missing.values() if v))])

    tbl = Table(data, colWidths=[5 * cm, 11 * cm])
    tbl.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#16213e')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), FONT_BOLD),
        ('FONTNAME', (0, 1), (-1, -1), FONT_NORMAL),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#f0f4ff'), colors.white]),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#cccccc')),
        ('PADDING', (0, 0), (-1, -1), 6),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))
    elements.append(tbl)
    elements.append(Spacer(1, 0.5 * cm))
    return elements


def _stats_table(stats: dict, t: dict, style_map: dict) -> list:
    if not stats:
        return []

    elements = [
        Paragraph(t['desc_stats'], style_map['h1']),
        HRFlowable(width='100%', thickness=1, color=colors.HexColor('#16213e')),
        Spacer(1, 0.3 * cm),
    ]

    headers = [t['col_header'], t['mean'], t['std'], t['min'],
               t['q25'], t['median'], t['q75'], t['max'], t['skewness']]
    data = [headers]

    for col, s in stats.items():
        skew = f"{s['skewness']:.3f}" if s.get('skewness') is not None else '-'
        data.append([
            col[:18],
            f"{s['mean']:.3f}", f"{s['std']:.3f}",
            f"{s['min']:.3f}", f"{s['q25']:.3f}",
            f"{s['median']:.3f}", f"{s['q75']:.3f}",
            f"{s['max']:.3f}", skew,
        ])

    col_widths = [4 * cm] + [1.8 * cm] * 8
    tbl = Table(data, colWidths=col_widths, repeatRows=1)
    tbl.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#0f3460')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), FONT_BOLD),
        ('FONTNAME', (0, 1), (-1, -1), FONT_NORMAL),
        ('FONTSIZE', (0, 0), (-1, -1), 8),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#e8f0ff'), colors.white]),
        ('GRID', (0, 0), (-1, -1), 0.4, colors.HexColor('#bbbbbb')),
        ('PADDING', (0, 0), (-1, -1), 5),
        ('ALIGN', (1, 0), (-1, -1), 'RIGHT'),
    ]))
    elements.append(tbl)
    elements.append(Spacer(1, 0.5 * cm))
    return elements


def _outlier_table(outliers: dict, t: dict, style_map: dict) -> list:
    if not outliers:
        return []

    elements = [
        Paragraph(t['outlier_title'], style_map['h1']),
        HRFlowable(width='100%', thickness=1, color=colors.HexColor('#16213e')),
        Spacer(1, 0.3 * cm),
    ]

    data = [[t['col_header'], t['iqr_count'], t['iqr_pct'],
             t['zscore_count'], t['zscore_pct'], t['lower_bound'], t['upper_bound']]]
    for col, info in outliers.items():
        iqr = info.get('iqr', {})
        zscore = info.get('zscore', {})
        data.append([
            col[:18],
            str(iqr.get('count', 0)),
            f"{iqr.get('percentage', 0):.1f}%",
            str(zscore.get('count', 0)),
            f"{zscore.get('percentage', 0):.1f}%",
            f"{iqr.get('lower_bound', 0):.3f}",
            f"{iqr.get('upper_bound', 0):.3f}",
        ])

    tbl = Table(data, colWidths=[3.5*cm, 2.2*cm, 1.8*cm, 2.8*cm, 2.2*cm, 2.5*cm, 2.5*cm])
    tbl.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#e74c3c')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), FONT_BOLD),
        ('FONTNAME', (0, 1), (-1, -1), FONT_NORMAL),
        ('FONTSIZE', (0, 0), (-1, -1), 8),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#fff0f0'), colors.white]),
        ('GRID', (0, 0), (-1, -1), 0.4, colors.HexColor('#cccccc')),
        ('PADDING', (0, 0), (-1, -1), 5),
        ('ALIGN', (1, 0), (-1, -1), 'CENTER'),
    ]))
    elements.append(tbl)
    elements.append(Spacer(1, 0.5 * cm))
    return elements


def generate_pdf(analysis_result: dict, charts: dict,
                 filename: str, export_folder: str, lang: str = 'tr') -> str:
    """Analiz sonuçlarını ve grafikleri içeren PDF raporu oluşturur.
    lang: 'tr' (Türkçe) veya 'en' (İngilizce)
    """
    t = TRANSLATIONS.get(lang, TRANSLATIONS['tr'])

    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    pdf_name = f"report_{lang}_{timestamp}.pdf"
    pdf_path = os.path.join(export_folder, pdf_name)

    doc = SimpleDocTemplate(
        pdf_path, pagesize=A4,
        leftMargin=MARGIN, rightMargin=MARGIN,
        topMargin=MARGIN, bottomMargin=MARGIN
    )
    sm = _styles()
    elements = []

    # ── Kapak ────────────────────────────────────────────────────────────────
    elements.append(Spacer(1, 1 * cm))
    elements.append(Paragraph(t['report_title'], sm['title']))
    elements.append(Paragraph(f"{t['file_label']}: {filename}", sm['subtitle']))
    elements.append(Paragraph(
        f"{t['created_label']}: {datetime.now().strftime('%d.%m.%Y %H:%M')}",
        sm['subtitle']
    ))
    elements.append(HRFlowable(width='100%', thickness=2, color=colors.HexColor('#16213e')))
    elements.append(Spacer(1, 0.8 * cm))

    # ── Özet ─────────────────────────────────────────────────────────────────
    if 'summary' in analysis_result:
        elements += _summary_table(analysis_result['summary'], t, sm)

    # ── İstatistikler ─────────────────────────────────────────────────────────
    if 'descriptive_stats' in analysis_result:
        elements.append(PageBreak())
        elements += _stats_table(analysis_result['descriptive_stats'], t, sm)

    # ── Outlier ───────────────────────────────────────────────────────────────
    if 'outliers' in analysis_result:
        elements += _outlier_table(analysis_result['outliers'], t, sm)

    # ── Grafikler ─────────────────────────────────────────────────────────────
    elements.append(PageBreak())
    elements.append(Paragraph(t['charts_title'], sm['h1']))
    elements.append(HRFlowable(width='100%', thickness=1, color=colors.HexColor('#16213e')))
    elements.append(Spacer(1, 0.3 * cm))

    chart_order = [
        ('missing_values',    t['missing_chart']),
        ('correlation_heatmap', t['corr_chart']),
        ('boxplot',           t['box_chart']),
        ('scatter',           t['scatter_chart']),
    ]
    for key, title in chart_order:
        if key in charts and charts[key]:
            elements.append(Paragraph(title, sm['h2']))
            elements.append(_base64_to_image(charts[key], width=16 * cm))
            elements.append(Paragraph(title, sm['caption']))
            elements.append(Spacer(1, 0.5 * cm))

    if 'histograms' in charts:
        elements.append(Paragraph(t['hist_section'], sm['h2']))
        for col, b64 in charts['histograms'].items():
            elements.append(Paragraph(col, sm['caption']))
            elements.append(_base64_to_image(b64, width=15 * cm))
            elements.append(Spacer(1, 0.4 * cm))

    def on_page(canvas, doc):
        canvas.saveState()
        canvas.setFont(FONT_NORMAL, 8)
        canvas.setFillColor(colors.HexColor('#888888'))
        canvas.drawCentredString(
            PAGE_W / 2, 1.0 * cm,
            f"{t['footer']}   |   {doc.page}"
        )
        canvas.restoreState()

    doc.build(elements, onFirstPage=on_page, onLaterPages=on_page)
    return pdf_path
