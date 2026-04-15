"""
Veri Analizi Platformu — Detaylı Eğitim & Sunum PDF'i
Her kod bloğunu, hesaplamayı ve mimariyi sıfırdan açıklar.
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, PageBreak, KeepTogether
)
from reportlab.platypus.flowables import HRFlowable
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import os, sys

OUTPUT = r"C:\Users\ridva\Desktop\project\data-analysis-platform\VeriAnaliziPlatformu_Detayli_Rehber.pdf"

# ── TÜRKÇE FONT KAYDI ────────────────────────────────────────────────────────
FONTS_DIR = r"C:\Windows\Fonts"
pdfmetrics.registerFont(TTFont('Arial',        os.path.join(FONTS_DIR, 'arial.ttf')))
pdfmetrics.registerFont(TTFont('Arial-Bold',   os.path.join(FONTS_DIR, 'arialbd.ttf')))
pdfmetrics.registerFont(TTFont('Arial-Italic', os.path.join(FONTS_DIR, 'ariali.ttf')))
pdfmetrics.registerFont(TTFont('CourierNew',      os.path.join(FONTS_DIR, 'cour.ttf')))
pdfmetrics.registerFont(TTFont('CourierNew-Bold', os.path.join(FONTS_DIR, 'courbd.ttf')))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily('Arial', normal='Arial', bold='Arial-Bold', italic='Arial-Italic', boldItalic='Arial-Bold')

# ── RENKLER ──────────────────────────────────────────────────────────────────
C_DARK      = colors.HexColor('#0d1b2a')   # Başlık arka plan
C_BLUE      = colors.HexColor('#1565C0')   # Bölüm başlıkları
C_TEAL      = colors.HexColor('#00796B')   # Alt başlıklar
C_ORANGE    = colors.HexColor('#E65100')   # Vurgu / uyarı
C_PURPLE    = colors.HexColor('#6A1B9A')   # Kod blokları başlığı
C_YELLOW_BG = colors.HexColor('#FFFDE7')   # Bilgi kutusu arka planı
C_CODE_BG   = colors.HexColor('#1E1E2E')   # Kod arka planı
C_CODE_FG   = colors.HexColor('#CDD6F4')   # Kod yazı rengi
C_GREEN_BG  = colors.HexColor('#E8F5E9')
C_BLUE_BG   = colors.HexColor('#E3F2FD')
C_PURPLE_BG = colors.HexColor('#F3E5F5')
C_ORANGE_BG = colors.HexColor('#FFF3E0')
C_LIGHT     = colors.HexColor('#F5F7FA')
C_BORDER    = colors.HexColor('#CFD8DC')
C_WHITE     = colors.white

PAGE_W, PAGE_H = A4
MARGIN = 1.8 * cm


# ── STİLLER ──────────────────────────────────────────────────────────────────
def build_styles():
    base = getSampleStyleSheet()
    s = {}

    s['cover_title'] = ParagraphStyle(
        'CoverTitle', fontSize=28, textColor=C_WHITE, alignment=TA_CENTER,
        fontName='Arial-Bold', spaceAfter=8, leading=36
    )
    s['cover_sub'] = ParagraphStyle(
        'CoverSub', fontSize=14, textColor=colors.HexColor('#90CAF9'),
        alignment=TA_CENTER, fontName='Arial', spaceAfter=6, leading=20
    )
    s['cover_note'] = ParagraphStyle(
        'CoverNote', fontSize=10, textColor=colors.HexColor('#B0BEC5'),
        alignment=TA_CENTER, fontName='Arial', leading=15
    )
    s['chapter'] = ParagraphStyle(
        'Chapter', fontSize=18, textColor=C_WHITE, fontName='Arial-Bold',
        spaceAfter=4, spaceBefore=0, leading=24
    )
    s['section'] = ParagraphStyle(
        'Section', fontSize=13, textColor=C_BLUE, fontName='Arial-Bold',
        spaceBefore=14, spaceAfter=6, leading=18
    )
    s['subsection'] = ParagraphStyle(
        'SubSection', fontSize=11, textColor=C_TEAL, fontName='Arial-Bold',
        spaceBefore=10, spaceAfter=4, leading=16
    )
    s['body'] = ParagraphStyle(
        'Body', fontSize=9.5, textColor=C_DARK, fontName='Arial',
        spaceAfter=5, leading=16, alignment=TA_JUSTIFY
    )
    s['body_bold'] = ParagraphStyle(
        'BodyBold', fontSize=9.5, textColor=C_DARK, fontName='Arial-Bold',
        spaceAfter=4, leading=16
    )
    s['code_label'] = ParagraphStyle(
        'CodeLabel', fontSize=8.5, textColor=C_WHITE, fontName='Arial-Bold',
        spaceAfter=0, leading=13
    )
    s['code'] = ParagraphStyle(
        'Code', fontSize=8, textColor=C_CODE_FG, fontName='CourierNew',
        spaceAfter=0, leading=13, leftIndent=6
    )
    s['bullet'] = ParagraphStyle(
        'Bullet', fontSize=9.5, textColor=C_DARK, fontName='Arial',
        spaceAfter=4, leading=16, leftIndent=12, bulletIndent=0
    )
    s['info_title'] = ParagraphStyle(
        'InfoTitle', fontSize=10, textColor=C_BLUE, fontName='Arial-Bold',
        spaceAfter=3, leading=15
    )
    s['info_body'] = ParagraphStyle(
        'InfoBody', fontSize=9, textColor=C_DARK, fontName='Arial',
        spaceAfter=3, leading=14, alignment=TA_JUSTIFY
    )
    s['caption'] = ParagraphStyle(
        'Caption', fontSize=8, textColor=colors.HexColor('#607D8B'),
        fontName='Arial', alignment=TA_CENTER, spaceAfter=4, leading=12
    )
    s['formula'] = ParagraphStyle(
        'Formula', fontSize=10, textColor=C_PURPLE, fontName='CourierNew-Bold',
        alignment=TA_CENTER, spaceAfter=6, spaceBefore=6, leading=16
    )
    s['toc_item'] = ParagraphStyle(
        'TocItem', fontSize=10, textColor=C_DARK, fontName='Arial',
        spaceAfter=5, leading=16, leftIndent=0
    )
    s['toc_sub'] = ParagraphStyle(
        'TocSub', fontSize=9, textColor=colors.HexColor('#546E7A'),
        fontName='Arial', spaceAfter=3, leading=14, leftIndent=16
    )
    return s


# ── YARDIMCI BILEŞENLER ───────────────────────────────────────────────────────

def chapter_header(title, subtitle=None, color=C_DARK):
    """Renkli bölüm başlığı."""
    s = build_styles()
    items = []
    tbl_data = [[Paragraph(title, s['chapter'])]]
    if subtitle:
        tbl_data.append([Paragraph(subtitle, s['cover_note'])])
    tbl = Table(tbl_data, colWidths=[PAGE_W - 2*MARGIN])
    tbl.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), color),
        ('PADDING', (0,0), (-1,-1), 10),
        ('ROUNDEDCORNERS', [6]),
        ('TOPPADDING', (0,0), (-1,0), 14),
        ('BOTTOMPADDING', (0,-1), (-1,-1), 14),
    ]))
    items.append(tbl)
    items.append(Spacer(1, 0.4*cm))
    return items


def code_block(label, code_lines, bg=C_CODE_BG):
    """Karanlık temalı kod bloğu."""
    s = build_styles()
    content = []

    # Başlık satırı
    header = Table([[Paragraph(f"  📄 {label}", s['code_label'])]],
                   colWidths=[PAGE_W - 2*MARGIN])
    header.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), C_PURPLE),
        ('PADDING', (0,0), (-1,-1), 6),
    ]))
    content.append(header)

    # Kod satırları
    code_rows = [[Paragraph(line.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;'),
                             s['code'])] for line in code_lines]
    code_tbl = Table(code_rows, colWidths=[PAGE_W - 2*MARGIN])
    code_tbl.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), bg),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
    ]))
    content.append(code_tbl)
    content.append(Spacer(1, 0.3*cm))
    return content


def info_box(title, text, bg=C_BLUE_BG, border_color=C_BLUE):
    """Renkli bilgi kutusu."""
    s = build_styles()
    rows = [[Paragraph(f"ℹ  {title}", s['info_title'])],
            [Paragraph(text, s['info_body'])]]
    tbl = Table(rows, colWidths=[PAGE_W - 2*MARGIN])
    tbl.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), bg),
        ('LINEAFTER', (0,0), (0,-1), 0, C_WHITE),
        ('LINEBEFORE', (0,0), (0,-1), 4, border_color),
        ('PADDING', (0,0), (-1,-1), 10),
        ('TOPPADDING', (0,0), (-1,0), 8),
        ('BOTTOMPADDING', (0,-1), (-1,-1), 8),
    ]))
    return [tbl, Spacer(1, 0.3*cm)]


def two_col_table(left_items, right_items, s, bg_left=C_BLUE_BG, bg_right=C_GREEN_BG):
    """İki sütunlu karşılaştırma tablosu."""
    left_text = '<br/>'.join(f"• {x}" for x in left_items)
    right_text = '<br/>'.join(f"• {x}" for x in right_items)
    data = [[Paragraph(left_text, s['info_body']),
             Paragraph(right_text, s['info_body'])]]
    half = (PAGE_W - 2*MARGIN - 0.3*cm) / 2
    tbl = Table(data, colWidths=[half, half])
    tbl.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (0,-1), bg_left),
        ('BACKGROUND', (1,0), (1,-1), bg_right),
        ('PADDING', (0,0), (-1,-1), 10),
        ('GRID', (0,0), (-1,-1), 0.5, C_BORDER),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    return [tbl, Spacer(1, 0.3*cm)]


def divider(color=C_BORDER):
    return [HRFlowable(width='100%', thickness=1, color=color), Spacer(1, 0.2*cm)]


def pill_row(items, colors_list):
    """Renkli etiket satırı."""
    s = build_styles()
    cells = []
    for text, c in zip(items, colors_list):
        p = Paragraph(f"<b>{text}</b>", ParagraphStyle('Pill', fontSize=9,
            textColor=C_WHITE, fontName='Arial-Bold', alignment=TA_CENTER, leading=14))
        cells.append(p)
    tbl = Table([cells], colWidths=[(PAGE_W - 2*MARGIN)/len(items)]*len(items))
    style_cmds = [('PADDING', (0,0), (-1,-1), 7), ('VALIGN', (0,0), (-1,-1), 'MIDDLE')]
    for i, c in enumerate(colors_list):
        style_cmds.append(('BACKGROUND', (i,0), (i,0), c))
    tbl.setStyle(TableStyle(style_cmds))
    return [tbl, Spacer(1, 0.3*cm)]


# ── SAYFA NUMARASI ────────────────────────────────────────────────────────────
class NumberedCanvas:
    pass  # SimpleDocTemplate'ın onLaterPages ile halledelim


def on_page(canvas, doc):
    canvas.saveState()
    canvas.setFont('Helvetica', 8)
    canvas.setFillColor(colors.HexColor('#90A4AE'))
    canvas.drawCentredString(PAGE_W/2, 1.1*cm,
        f"Veri Analizi Platformu — Detaylı Rehber   |   Sayfa {doc.page}")
    canvas.restoreState()


# ── KAPAK SAYFASI ─────────────────────────────────────────────────────────────
def build_cover(s):
    elems = []

    # Tam sayfa başlık bloğu
    cover_data = [
        [Paragraph("VERİ ANALİZİ PLATFORMU", s['cover_title'])],
        [Paragraph("Detaylı Kod Rehberi &amp; Sunum Dökümanı", s['cover_sub'])],
        [Spacer(1, 0.4*cm)],
        [Paragraph("Flask · React · Pandas · Matplotlib · ReportLab", s['cover_note'])],
        [Spacer(1, 0.6*cm)],
        [HRFlowable(width='60%', thickness=2, color=colors.HexColor('#42A5F5'), hAlign='CENTER')],
        [Spacer(1, 0.6*cm)],
        [Paragraph(
            "Bu doküman projeyi hiç duymamış birine sıfırdan anlatmak için hazırlanmıştır.<br/>"
            "Her dosya, her fonksiyon, her hesaplama adım adım açıklanmıştır.",
            s['cover_note'])],
        [Spacer(1, 1.5*cm)],
        [Paragraph("Nisan 2026", s['cover_note'])],
    ]
    tbl = Table(cover_data, colWidths=[PAGE_W - 2*MARGIN])
    tbl.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), C_DARK),
        ('PADDING', (0,0), (-1,-1), 16),
        ('TOPPADDING', (0,0), (-1,0), 50),
        ('BOTTOMPADDING', (0,-1), (-1,-1), 50),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    elems.append(tbl)
    elems.append(Spacer(1, 0.8*cm))

    # Özet kartlar
    cards = [
        ("11", "Kaynak Dosya"),
        ("500+", "Test Verisi Satırı"),
        ("6", "Grafik Türü"),
        ("3", "Analiz Yöntemi"),
        ("PDF", "Export Desteği"),
    ]
    card_cells = []
    for val, label in cards:
        cell = [
            Paragraph(f"<b>{val}</b>", ParagraphStyle('CV', fontSize=18,
                textColor=C_BLUE, fontName='Arial-Bold', alignment=TA_CENTER, leading=22)),
            Paragraph(label, ParagraphStyle('CL', fontSize=8,
                textColor=colors.HexColor('#546E7A'), fontName='Arial',
                alignment=TA_CENTER, leading=12))
        ]
        card_cells.append(cell)

    card_rows = [list(row) for row in zip(*card_cells)]  # transpose

    for i, (val, label) in enumerate(cards):
        v = Paragraph(f"<b>{val}</b>", ParagraphStyle('CV', fontSize=20,
            textColor=C_BLUE, fontName='Arial-Bold', alignment=TA_CENTER, leading=26))
        l = Paragraph(label, ParagraphStyle('CL', fontSize=8.5,
            textColor=colors.HexColor('#546E7A'), fontName='Arial',
            alignment=TA_CENTER, leading=13))
        card_cells[i] = [v, l]

    tbl2 = Table([[c[0] for c in card_cells],
                  [c[1] for c in card_cells]],
                 colWidths=[(PAGE_W - 2*MARGIN)/5]*5)
    tbl2.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), C_LIGHT),
        ('GRID', (0,0), (-1,-1), 0.5, C_BORDER),
        ('PADDING', (0,0), (-1,-1), 10),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,0), 14),
        ('BOTTOMPADDING', (0,-1), (-1,-1), 10),
    ]))
    elems.append(tbl2)
    elems.append(PageBreak())
    return elems


# ── İÇİNDEKİLER ──────────────────────────────────────────────────────────────
def build_toc(s):
    elems = []
    elems += chapter_header("📋  İÇİNDEKİLER", "Bu rehberde neler var?", color=C_BLUE)

    chapters = [
        ("1", "Proje Nedir? Ne İşe Yarar?", [
            "1.1  Projenin amacı ve hedef kitlesi",
            "1.2  Kullanıcı adımları — dosya yükle, analiz et, indir",
        ]),
        ("2", "Teknoloji Yığını — Hangi Araç Ne İçin?", [
            "2.1  Backend: Python + Flask",
            "2.2  Frontend: React.js",
            "2.3  Veri işleme: Pandas & NumPy",
            "2.4  Görselleştirme: Matplotlib & Seaborn",
            "2.5  PDF üretimi: ReportLab",
        ]),
        ("3", "Proje Klasör Yapısı", [
            "3.1  Dosya ağacı ve her dosyanın rolü",
        ]),
        ("4", "Backend — Flask Uygulaması", [
            "4.1  app.py — Uygulamanın kalbi",
            "4.2  config.py — Ayarlar dosyası",
            "4.3  routes/upload.py — Dosya yükleme API'si",
            "4.4  routes/analysis.py — Analiz API'si",
            "4.5  routes/export.py — PDF dışa aktarma API'si",
        ]),
        ("5", "Servisler — İş Mantığı Katmanı", [
            "5.1  services/analyzer.py — İstatistiksel hesaplamalar",
            "5.2  services/chart_generator.py — Grafik üretimi",
            "5.3  services/pdf_exporter.py — PDF rapor motoru",
        ]),
        ("6", "İstatistiksel Kavramlar — Hesaplamalar Nasıl Çalışır?", [
            "6.1  Ortalama, Medyan, Standart Sapma",
            "6.2  Çarpıklık (Skewness) ve Basıklık (Kurtosis)",
            "6.3  Korelasyon Analizi",
            "6.4  Outlier (Aykırı Değer) Tespiti — IQR ve Z-Score",
        ]),
        ("7", "Frontend — React Arayüzü", [
            "7.1  App.jsx — Ana bileşen ve state yönetimi",
            "7.2  FileUpload.jsx — Drag & drop yükleme",
            "7.3  Diğer bileşenler (StatsPanel, ChartsPanel, vb.)",
            "7.4  utils/api.js — Backend ile iletişim",
        ]),
        ("8", "Veri Akışı — Dosya Yüklemeden PDF'e", [
            "8.1  Adım adım tam akış diyagramı",
        ]),
        ("9", "Nasıl Çalıştırılır?", [
            "9.1  Gereksinimler ve kurulum",
            "9.2  Backend & Frontend başlatma",
        ]),
        ("10", "Yeni Özellikler ve Güncellemeler", [
            "10.1  Karanlık / Aydınlık Mod — CSS değişkenleri ve localStorage",
            "10.2  Türkçe / İngilizce Dil Desteği (i18n) — arayüz ve PDF",
            "10.3  PDF'de Türkçe Karakter Sorunu ve Çözümü — Windows TTF font",
            "10.4  İndirilen PDF'in Adı 'anonymous' Görünme Sorunu — RFC 5987",
            "10.5  Geniş Test Verisi — 2000 satır, 17 sütun",
        ]),
    ]

    for num, title, subs in chapters:
        row = Table(
            [[Paragraph(f"<b>{num}</b>", ParagraphStyle('N', fontSize=11,
                textColor=C_WHITE, fontName='Arial-Bold', alignment=TA_CENTER, leading=16)),
              Paragraph(f"<b>{title}</b>", s['toc_item'])]],
            colWidths=[0.8*cm, PAGE_W - 2*MARGIN - 0.8*cm]
        )
        row.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (0,0), C_BLUE),
            ('BACKGROUND', (1,0), (1,0), C_LIGHT),
            ('PADDING', (0,0), (-1,-1), 6),
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ]))
        elems.append(row)
        for sub in subs:
            elems.append(Paragraph(f"    ↳  {sub}", s['toc_sub']))
        elems.append(Spacer(1, 0.15*cm))

    elems.append(PageBreak())
    return elems


# ── BÖLÜM 1: PROJE NEDİR ──────────────────────────────────────────────────────
def build_section1(s):
    elems = []
    elems += chapter_header("BÖLÜM 1", "Proje Nedir? Ne İşe Yarar?", color=C_BLUE)

    elems.append(Paragraph("1.1  Projenin Amacı", s['section']))
    elems.append(Paragraph(
        "Bu proje, ham veri dosyalarını (CSV, Excel, JSON) yükleyip anında istatistiksel analiz yapan, "
        "görsel grafikler üreten ve sonuçları PDF raporu olarak indirmeye izin veren bir web uygulamasıdır. "
        "Kullanıcının tek satır kod yazmasına gerek yoktur — her şey tıklama ve sürükle-bırak ile çalışır.",
        s['body']))

    elems += info_box(
        "Gerçek Hayat Örneği",
        "Bir insan kaynakları yöneticisinin elinde 500 çalışanın maaş, deneyim ve performans verileri var. "
        "Bu platformla dosyayı yükleyip 10 saniyede şu soruları yanıtlayabilir: "
        "Ortalama maaş nedir? Maaş ile deneyim arasında korelasyon var mı? "
        "Hangi çalışanların maaşı aykırı değer (outlier)? Tüm bu bilgileri PDF'e aktarabilir.",
        C_YELLOW_BG, C_ORANGE
    )

    elems.append(Paragraph("1.2  Kullanıcı Adımları", s['section']))
    steps = [
        ("Adım 1", "Dosya Yükle", "CSV, Excel (.xlsx/.xls) veya JSON dosyasını arayüze sürükle-bırak ya da tıklayarak seç.", C_BLUE),
        ("Adım 2", "Otomatik Analiz", "Sistem arka planda Pandas ile dosyayı okur, istatistikleri hesaplar, Matplotlib ile grafikleri üretir.", C_TEAL),
        ("Adım 3", "Sonuçları İncele", "Özet, İstatistikler, Korelasyon ve Grafikler sekmelerinde tüm sonuçları gör.", C_PURPLE),
        ("Adım 4", "PDF İndir", "PDF İndir butonuyla tüm analiz sonuçlarını ve grafikleri içeren profesyonel raporu indir.", C_ORANGE),
    ]
    for kisa, baslik, aciklama, renk in steps:
        row = Table(
            [[Paragraph(f"<b>{kisa}</b>", ParagraphStyle('SN', fontSize=9,
                textColor=C_WHITE, fontName='Arial-Bold', alignment=TA_CENTER, leading=14)),
              Paragraph(f"<b>{baslik}:</b>  {aciklama}", s['body'])]],
            colWidths=[1.8*cm, PAGE_W - 2*MARGIN - 1.8*cm]
        )
        row.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (0,0), renk),
            ('BACKGROUND', (1,0), (1,0), C_LIGHT),
            ('PADDING', (0,0), (-1,-1), 8),
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
            ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ]))
        elems.append(row)
        elems.append(Spacer(1, 0.2*cm))

    elems.append(PageBreak())
    return elems


# ── BÖLÜM 2: TEKNOLOJİ YIĞINI ────────────────────────────────────────────────
def build_section2(s):
    elems = []
    elems += chapter_header("BÖLÜM 2", "Teknoloji Yığını — Hangi Araç Ne İçin?", color=C_TEAL)

    techs = [
        ("🐍  Python 3.14", "Temel programlama dili. Hem backend hem de veri işleme bu dilde yazılır. "
         "Geniş kütüphane ekosistemi sayesinde veri bilimi için en popüler seçenektir.", C_GREEN_BG),
        ("⚗️  Flask", "Python ile yazılmış hafif bir web çerçevesidir (framework). "
         "Uygulamanın 'API sunucusu' rolünü üstlenir. Tarayıcı /api/upload gibi bir adrese istek gönderince "
         "Flask bu isteği alır, işler ve JSON cevabı döndürür.", C_BLUE_BG),
        ("⚛️  React.js", "Facebook tarafından geliştirilen JavaScript kütüphanesidir. "
         "Kullanıcının gördüğü arayüzü (butonlar, tablolar, grafikler) oluşturur. "
         "Sayfa yenilenmeden dinamik olarak güncellenen bileşenlerden oluşur.", C_PURPLE_BG),
        ("🐼  Pandas", "Python'un veri analizi kütüphanesidir. Excel'e benzer tablo yapısı (DataFrame) sağlar. "
         "Ortalama almak, eksik değerleri bulmak, sütunları filtrelemek gibi işlemleri tek satır kodla yapar.", C_GREEN_BG),
        ("🔢  NumPy", "Sayısal hesaplama kütüphanesidir. Hızlı dizi (array) işlemleri yapar. "
         "Pandas'ın alt katmanında kullanılır. Z-score hesaplamalarında doğrudan kullanılır.", C_YELLOW_BG),
        ("📊  Matplotlib + Seaborn", "Grafik çizim kütüphaneleridir. Histogram, box plot, scatter plot, "
         "ısı haritası gibi görseller üretir. Üretilen grafikler PNG formatında base64 string'e "
         "dönüştürülerek tarayıcıya gönderilir.", C_ORANGE_BG),
        ("📄  ReportLab", "PDF belgesi oluşturma kütüphanesidir. Başlıklar, tablolar, görseller ve "
         "biçimlendirilmiş metinleri birleştirerek profesyonel PDF raporu üretir.", C_BLUE_BG),
        ("🔗  Axios", "JavaScript HTTP istemci kütüphanesidir. React frontend'i Flask backend'ine "
         "bu kütüphane aracılığıyla bağlanır. Dosya yükleme, veri alma gibi istekleri gönderir.", C_PURPLE_BG),
    ]

    for name, desc, bg in techs:
        row = Table([[Paragraph(f"<b>{name}</b>", s['subsection']),
                      Paragraph(desc, s['info_body'])]],
                    colWidths=[4*cm, PAGE_W - 2*MARGIN - 4*cm])
        row.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), bg),
            ('PADDING', (0,0), (-1,-1), 8),
            ('VALIGN', (0,0), (-1,-1), 'TOP'),
            ('LINEBEFORE', (0,0), (0,-1), 4, C_TEAL),
        ]))
        elems.append(row)
        elems.append(Spacer(1, 0.25*cm))

    elems.append(PageBreak())
    return elems


# ── BÖLÜM 3: KLASÖR YAPISI ────────────────────────────────────────────────────
def build_section3(s):
    elems = []
    elems += chapter_header("BÖLÜM 3", "Proje Klasör Yapısı", color=C_PURPLE)

    elems.append(Paragraph(
        "Proje iki ana klasörden oluşur: <b>backend-data-analysis</b> (sunucu tarafı) ve "
        "<b>frontend-data-analysis</b> (kullanıcı arayüzü). Bu ayrım, her katmanın bağımsız "
        "geliştirilmesine ve test edilmesine olanak tanır.",
        s['body']))
    elems.append(Spacer(1, 0.3*cm))

    tree = [
        ("data-analysis-platform/",             "Ana proje klasörü",              0, C_DARK),
        ("├── backend-data-analysis/",           "Python/Flask sunucusu",          1, C_BLUE),
        ("│   ├── app.py",                       "Uygulamanın başlangıç noktası",  2, C_TEAL),
        ("│   ├── config.py",                    "Ayarlar (klasör yolları, limitler)", 2, C_TEAL),
        ("│   ├── requirements.txt",             "Kurulacak Python paketleri listesi", 2, C_TEAL),
        ("│   ├── routes/",                      "API endpoint'leri (URL yönlendirme)", 2, C_ORANGE),
        ("│   │   ├── upload.py",                "POST /api/upload  → dosya al", 3, C_ORANGE),
        ("│   │   ├── analysis.py",              "GET  /api/analyze → analiz yap", 3, C_ORANGE),
        ("│   │   └── export.py",                "POST /api/export  → PDF üret", 3, C_ORANGE),
        ("│   ├── services/",                    "İş mantığı (hesaplamalar, grafikler)", 2, C_PURPLE),
        ("│   │   ├── analyzer.py",              "İstatistiksel analiz fonksiyonları", 3, C_PURPLE),
        ("│   │   ├── chart_generator.py",       "Grafik üretim fonksiyonları", 3, C_PURPLE),
        ("│   │   └── pdf_exporter.py",          "PDF raporu oluşturma motoru", 3, C_PURPLE),
        ("│   ├── uploads/",                     "Yüklenen dosyaların geçici depolanması", 2, C_TEAL),
        ("│   └── exports/",                     "Üretilen PDF'lerin kaydedildiği yer", 2, C_TEAL),
        ("├── frontend-data-analysis/",          "React kullanıcı arayüzü",        1, C_BLUE),
        ("│   ├── src/",                         "Kaynak kod klasörü",             2, C_TEAL),
        ("│   │   ├── App.jsx",                  "Ana bileşen, state yönetimi",    3, C_TEAL),
        ("│   │   ├── components/",              "Yeniden kullanılabilir UI parçaları", 3, C_ORANGE),
        ("│   │   │   ├── FileUpload.jsx",       "Drag&drop dosya yükleme alanı",  4, C_ORANGE),
        ("│   │   │   ├── SummaryPanel.jsx",     "Özet bilgiler sekmesi",          4, C_ORANGE),
        ("│   │   │   ├── StatsPanel.jsx",       "İstatistik tablosu sekmesi",     4, C_ORANGE),
        ("│   │   │   ├── CorrelationPanel.jsx", "Korelasyon matrisi sekmesi",     4, C_ORANGE),
        ("│   │   │   └── ChartsPanel.jsx",      "Grafikler sekmesi",              4, C_ORANGE),
        ("│   │   └── utils/api.js",             "Backend API çağrıları",          3, C_PURPLE),
        ("│   └── package.json",                 "Node.js bağımlılıkları",         2, C_TEAL),
        ("├── start_backend.bat",                "Backend'i tek tıkla başlatır",   1, C_BLUE),
        ("└── start_frontend.bat",               "Frontend'i tek tıkla başlatır",  1, C_BLUE),
    ]

    indent_sizes = [0, 0.5*cm, 1.2*cm, 1.9*cm, 2.6*cm]
    for path, desc, level, color in tree:
        row = Table(
            [[Paragraph(f"<b>{path}</b>",
                        ParagraphStyle('TP', fontSize=8, fontName='CourierNew-Bold',
                                       textColor=color, leading=13, leftIndent=indent_sizes[level])),
              Paragraph(desc, ParagraphStyle('TD', fontSize=8.5, fontName='Arial',
                                              textColor=colors.HexColor('#455A64'), leading=13))]],
            colWidths=[9.5*cm, PAGE_W - 2*MARGIN - 9.5*cm]
        )
        bg = C_LIGHT if level % 2 == 0 else C_WHITE
        row.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), bg),
            ('PADDING', (0,0), (-1,-1), 4),
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ]))
        elems.append(row)

    elems.append(PageBreak())
    return elems


# ── BÖLÜM 4: BACKEND ─────────────────────────────────────────────────────────
def build_section4(s):
    elems = []
    elems += chapter_header("BÖLÜM 4", "Backend — Flask Uygulaması", color=C_ORANGE)

    # 4.1 app.py
    elems.append(Paragraph("4.1  app.py — Uygulamanın Kalbi", s['section']))
    elems.append(Paragraph(
        "<b>app.py</b>, projenin başladığı dosyadır. Tüm parçaları birbirine bağlar. "
        "Bir orkestra şefi gibi düşünebilirsiniz: kendi başına müzik çalmaz, "
        "ama hangi enstrümanın ne zaman çalacağını belirler.", s['body']))

    elems += code_block("backend-data-analysis/app.py", [
        "from flask import Flask",
        "from flask_cors import CORS",
        "from config import Config",
        "from routes.upload import upload_bp",
        "from routes.analysis import analysis_bp",
        "from routes.export import export_bp",
        "",
        "def create_app():",
        "    app = Flask(__name__)           # Flask uygulaması oluştur",
        "    app.config.from_object(Config)  # Ayarları yükle",
        "    Config.init_app(app)            # Klasörleri oluştur",
        "",
        "    CORS(app, resources={r'/api/*': {'origins': [",
        "        'http://localhost:3000']}})  # React'in erişimine izin ver",
        "",
        "    app.register_blueprint(upload_bp,   url_prefix='/api')",
        "    app.register_blueprint(analysis_bp, url_prefix='/api')",
        "    app.register_blueprint(export_bp,   url_prefix='/api')",
        "",
        "    @app.route('/api/health')",
        "    def health():",
        "        return {'status': 'ok'}     # Sağlık kontrolü",
        "",
        "    return app",
        "",
        "if __name__ == '__main__':",
        "    app = create_app()",
        "    app.run(debug=True, port=5000)  # http://localhost:5000",
    ])

    rows = [
        ["Kavram", "Ne Anlama Geliyor?"],
        ["Flask(__name__)", "Python uygulama nesnesi oluşturur. __name__ dosyanın adını verir."],
        ["CORS", "Cross-Origin Resource Sharing. React (port 3000) Flask'a (port 5000) istek yapabilsin diye izin verir."],
        ["Blueprint", "Büyük uygulamaları parçalara bölmek için kullanılır. Her route dosyası bir 'Blueprint'tir."],
        ["url_prefix='/api'", "Tüm endpoint'ler /api/... şeklinde başlar. Örn: /api/upload, /api/analyze"],
        ["debug=True", "Geliştirme modunda hataları ekranda gösterir ve kod değişince otomatik yeniden başlatır."],
    ]
    tbl = Table(rows, colWidths=[5*cm, PAGE_W - 2*MARGIN - 5*cm])
    tbl.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), C_ORANGE),
        ('TEXTCOLOR', (0,0), (-1,0), C_WHITE),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 9),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [C_ORANGE_BG, C_WHITE]),
        ('GRID', (0,0), (-1,-1), 0.5, C_BORDER),
        ('PADDING', (0,0), (-1,-1), 7),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    elems.append(tbl)
    elems.append(Spacer(1, 0.5*cm))

    # 4.2 config.py
    elems.append(Paragraph("4.2  config.py — Ayarlar Dosyası", s['section']))
    elems.append(Paragraph(
        "Uygulamanın tüm sabit değerlerini tek bir yerde toplar. "
        "İleride bir değeri değiştirmek istediğinizde tüm kodu karıştırmak yerine "
        "sadece bu dosyayı düzenlemeniz yeterlidir.", s['body']))

    elems += code_block("backend-data-analysis/config.py", [
        "import os",
        "",
        "BASE_DIR = os.path.abspath(os.path.dirname(__file__))",
        "# __file__ = bu Python dosyasının tam yolu",
        "# os.path.dirname → dosyanın bulunduğu klasör",
        "# os.path.abspath → göreceli yolu mutlak yola çevirir",
        "",
        "class Config:",
        "    SECRET_KEY = 'dev-secret-key'",
        "    UPLOAD_FOLDER  = os.path.join(BASE_DIR, 'uploads')",
        "    EXPORT_FOLDER  = os.path.join(BASE_DIR, 'exports')",
        "    MAX_CONTENT_LENGTH = 50 * 1024 * 1024  # 50 MB limit",
        "    ALLOWED_EXTENSIONS = {'csv', 'xlsx', 'xls', 'json'}",
        "",
        "    @staticmethod",
        "    def init_app(app):",
        "        os.makedirs(Config.UPLOAD_FOLDER, exist_ok=True)",
        "        os.makedirs(Config.EXPORT_FOLDER, exist_ok=True)",
        "        # exist_ok=True → klasör zaten varsa hata verme",
    ])

    # 4.3 upload.py
    elems.append(Paragraph("4.3  routes/upload.py — Dosya Yükleme API'si", s['section']))
    elems.append(Paragraph(
        "Kullanıcı bir dosya seçtiğinde React bu endpoint'e POST isteği gönderir. "
        "Flask dosyayı alır, güvenli bir isimle kaydeder ve dosya ID'sini geri döndürür. "
        "Bu ID sonraki isteklerde dosyayı bulmak için kullanılır.", s['body']))

    elems += code_block("backend-data-analysis/routes/upload.py", [
        "import uuid   # Benzersiz kimlik üretmek için",
        "from flask import Blueprint, request, jsonify, current_app",
        "",
        "upload_bp = Blueprint('upload', __name__)  # Blueprint oluştur",
        "",
        "def allowed_file(filename):",
        "    # 'rapor.csv' → ['rapor', 'csv'] → 'csv' → izin verildi mi?",
        "    return '.' in filename and \\",
        "           filename.rsplit('.', 1)[1].lower() in {'csv','xlsx','xls','json'}",
        "",
        "@upload_bp.route('/upload', methods=['POST'])",
        "def upload_file():",
        "    if 'file' not in request.files:",
        "        return jsonify({'error': 'Dosya bulunamadı'}), 400",
        "",
        "    file = request.files['file']  # Gelen dosyayı al",
        "",
        "    ext = file.filename.rsplit('.', 1)[1].lower()  # 'csv'",
        "    unique_name = f'{uuid.uuid4().hex}.{ext}'",
        "    # uuid4().hex → 'a3f9c2d1...' gibi 32 karakterli benzersiz id",
        "",
        "    save_path = os.path.join(current_app.config['UPLOAD_FOLDER'], unique_name)",
        "    file.save(save_path)  # Diske kaydet",
        "",
        "    return jsonify({",
        "        'file_id': unique_name,       # Frontend bunu saklayacak",
        "        'original_name': file.filename",
        "    }), 201  # 201 = Created (başarıyla oluşturuldu)",
    ])

    elems += info_box(
        "HTTP Durum Kodları Nedir?",
        "Sunucu her istekte bir sayısal kod döndürür. "
        "200 = Başarılı | 201 = Oluşturuldu | 400 = Hatalı istek | 404 = Bulunamadı | 500 = Sunucu hatası. "
        "Bu kodlar sayesinde React 'işlem başarılı mı değil mi?' sorusunu yanıtlayabilir.",
        C_BLUE_BG, C_BLUE
    )

    # 4.4 analysis.py route
    elems.append(Paragraph("4.4  routes/analysis.py — Analiz API'si", s['section']))
    elems.append(Paragraph(
        "Bu dosya analiz isteklerini karşılayan URL endpoint'lerini tanımlar. "
        "Gerçek hesaplama yapmaz — hesaplamayı <b>services/analyzer.py</b>'e devreder. "
        "Bu ayrım 'Separation of Concerns' (endişelerin ayrılması) prensibidir.", s['body']))

    elems += code_block("backend-data-analysis/routes/analysis.py (kısaltılmış)", [
        "@analysis_bp.route('/analyze/<file_id>', methods=['GET'])",
        "def analyze(file_id):                    # URL'deki <file_id> değişkene gelir",
        "    filepath = _get_filepath(file_id)    # uploads/ klasöründe dosyayı bul",
        "    if not filepath:",
        "        return jsonify({'error': 'Dosya bulunamadı'}), 404",
        "",
        "    result = run_full_analysis(filepath) # Tüm hesaplamalar burada",
        "    return jsonify(result), 200          # JSON olarak gönder",
        "",
        "@analysis_bp.route('/charts/<file_id>', methods=['GET'])",
        "def get_charts(file_id):",
        "    df = load_dataframe(filepath)        # Pandas DataFrame'e yükle",
        "    charts = generate_all_charts(df)     # Tüm grafikleri üret (base64)",
        "    return jsonify(charts), 200",
    ])

    elems.append(PageBreak())
    return elems


# ── BÖLÜM 5: SERVİSLER ───────────────────────────────────────────────────────
def build_section5(s):
    elems = []
    elems += chapter_header("BÖLÜM 5", "Servisler — İş Mantığı Katmanı", color=C_TEAL)

    # 5.1 analyzer.py
    elems.append(Paragraph("5.1  services/analyzer.py — İstatistiksel Hesaplamalar", s['section']))
    elems.append(Paragraph(
        "Bu dosya projenin 'beyin' kısmıdır. Tüm istatistiksel hesaplamalar burada yapılır. "
        "5 ana fonksiyon içerir:", s['body']))

    funcs = [
        ("load_dataframe(filepath)", "Dosyayı okur",
         "Uzantıya göre pd.read_csv / read_excel / read_json kullanır ve Pandas DataFrame döndürür."),
        ("get_summary(df)", "Genel özet",
         "Satır sayısı, sütun sayısı, sütun türleri, eksik değer sayıları."),
        ("get_descriptive_stats(df)", "Tanımlayıcı istatistikler",
         "Her sayısal sütun için: ortalama, standart sapma, min, max, çeyrekler, çarpıklık, basıklık."),
        ("get_correlation(df)", "Korelasyon matrisi",
         "Tüm sayısal sütun çiftleri arasındaki ilişki katsayısını hesaplar."),
        ("detect_outliers(df)", "Aykırı değer tespiti",
         "IQR ve Z-Score yöntemleriyle aykırı değerleri bulur ve sayar."),
    ]

    for fname, kisa, aciklama in funcs:
        row = Table(
            [[Paragraph(f"<b>{fname}</b>", ParagraphStyle('FN', fontSize=8.5,
                fontName='CourierNew-Bold', textColor=C_PURPLE, leading=14)),
              Paragraph(f"<b>{kisa}:</b>  {aciklama}", s['info_body'])]],
            colWidths=[6*cm, PAGE_W - 2*MARGIN - 6*cm]
        )
        row.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (0,0), C_PURPLE_BG),
            ('BACKGROUND', (1,0), (1,0), C_LIGHT),
            ('PADDING', (0,0), (-1,-1), 7),
            ('VALIGN', (0,0), (-1,-1), 'TOP'),
            ('LINEBEFORE', (0,0), (0,-1), 3, C_PURPLE),
        ]))
        elems.append(row)
        elems.append(Spacer(1, 0.2*cm))

    elems.append(Spacer(1, 0.3*cm))
    elems += code_block("services/analyzer.py — get_descriptive_stats() fonksiyonu", [
        "def get_descriptive_stats(df):",
        "    numeric_df = df.select_dtypes(include=[np.number])",
        "    # Yalnızca sayısal sütunları seç (int, float)",
        "",
        "    desc = numeric_df.describe().round(4)",
        "    # describe() şunu döndürür (otomatik olarak):",
        "    # count, mean, std, min, 25%, 50%, 75%, max",
        "",
        "    for col in numeric_df.columns:",
        "        series = numeric_df[col].dropna()  # Eksik değerleri çıkar",
        "",
        "        skewness = float(series.skew())",
        "        # Dağılımın simetrisini ölçer",
        "        # 0 = simetrik, >0 = sağa çarpık, <0 = sola çarpık",
        "",
        "        kurtosis = float(series.kurtosis())",
        "        # Dağılımın 'sivrilik' ölçüsü",
        "        # 0 = normal dağılım, >0 = sivri, <0 = basık",
        "",
        "        result[col] = {",
        "            'mean':     float(desc.loc['mean', col]),",
        "            'std':      float(desc.loc['std',  col]),",
        "            'variance': float(series.var()),",
        "            'skewness': round(skewness, 4),",
        "            ...",
        "        }",
    ])

    # 5.2 chart_generator.py
    elems.append(Paragraph("5.2  services/chart_generator.py — Grafik Üretimi", s['section']))
    elems.append(Paragraph(
        "Matplotlib ve Seaborn ile 6 farklı grafik türü üretir. Grafikler sunucuda PNG olarak çizilir, "
        "ardından base64 string'e çevrilip tarayıcıya gönderilir. "
        "Tarayıcı bu string'i doğrudan &lt;img&gt; etiketi olarak gösterebilir.", s['body']))

    charts_info = [
        ("histogram()", "Histogram + KDE", "Sayıların dağılımını gösterir. KDE (Kernel Density Estimate) eğrisi pürüzsüz dağılım tahmini yapar."),
        ("boxplot()", "Kutu Grafiği", "Min, Q1, Medyan, Q3, Max değerlerini ve outlier'ları tek bir görselde sunar."),
        ("correlation_heatmap()", "Korelasyon Isı Haritası", "Tüm sayısal sütunlar arası korelasyonu renk skalasıyla gösterir. Kırmızı=güçlü negatif, Yeşil=güçlü pozitif."),
        ("scatter_plot()", "Dağılım Grafiği", "İki sütun arasındaki ilişkiyi nokta nokta gösterir. Regresyon doğrusu da çizer."),
        ("bar_chart()", "Çubuk Grafik", "Kategorik sütunların frekans dağılımını gösterir."),
        ("missing_values_chart()", "Eksik Değer Grafiği", "Hangi sütunda kaç eksik değer olduğunu yüzde olarak gösterir."),
    ]

    chart_rows = [[
        Paragraph("<b>Fonksiyon</b>", s['body_bold']),
        Paragraph("<b>Grafik Türü</b>", s['body_bold']),
        Paragraph("<b>Ne İşe Yarar?</b>", s['body_bold']),
    ]]
    for fn, tip, acik in charts_info:
        chart_rows.append([
            Paragraph(fn, ParagraphStyle('CF', fontSize=8, fontName='CourierNew-Bold',
                                          textColor=C_PURPLE, leading=13)),
            Paragraph(tip, s['info_body']),
            Paragraph(acik, s['info_body']),
        ])
    tbl = Table(chart_rows, colWidths=[4*cm, 3.5*cm, PAGE_W - 2*MARGIN - 7.5*cm])
    tbl.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), C_TEAL),
        ('TEXTCOLOR', (0,0), (-1,0), C_WHITE),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 9),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [C_GREEN_BG, C_WHITE]),
        ('GRID', (0,0), (-1,-1), 0.5, C_BORDER),
        ('PADDING', (0,0), (-1,-1), 7),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    elems.append(tbl)
    elems.append(Spacer(1, 0.3*cm))

    elems += code_block("services/chart_generator.py — _fig_to_base64() açıklaması", [
        "def _fig_to_base64(fig):",
        "    buf = io.BytesIO()            # Bellekte sanal bir dosya aç",
        "    fig.savefig(buf,              # Grafiği bu bellek dosyasına kaydet",
        "        format='png',",
        "        dpi=120,                  # Çözünürlük: 120 piksel/inç",
        "        bbox_inches='tight')      # Boşlukları otomatik kırp",
        "    buf.seek(0)                   # Başa dön",
        "    encoded = base64.b64encode(   # Binary → Base64 text",
        "        buf.read()).decode('utf-8')",
        "    plt.close(fig)                # Belleği temizle",
        "    return f'data:image/png;base64,{encoded}'",
        "    # Tarayıcı bu string'i direkt <img src='...'> olarak kullanabilir",
    ])

    elems += info_box(
        "Base64 Nedir?",
        "Binary (ikili) veriyi metin karakterlerine dönüştürme yöntemidir. "
        "PNG resim dosyası 0 ve 1'lerden oluşur. JSON ile göndermek için bu ikili veriyi "
        "'data:image/png;base64,iVBORw0KGgo...' gibi bir metne çeviririz. "
        "Tarayıcı bu metni tekrar resme dönüştürür.",
        C_PURPLE_BG, C_PURPLE
    )

    elems.append(PageBreak())
    return elems


# ── BÖLÜM 6: İSTATİSTİKSEL KAVRAMLAR ────────────────────────────────────────
def build_section6(s):
    elems = []
    elems += chapter_header("BÖLÜM 6", "İstatistiksel Kavramlar — Hesaplamalar Nasıl Çalışır?", color=C_BLUE)

    # 6.1 Ortalama vb
    elems.append(Paragraph("6.1  Ortalama, Medyan, Standart Sapma", s['section']))

    concepts = [
        ("Ortalama (Mean)", "Tüm değerlerin toplamını değer sayısına bölmekle bulunur.",
         "Formül:  X̄ = (x₁ + x₂ + ... + xₙ) / n",
         "Örnek: Maaşlar [3000, 4000, 5000, 6000, 100000] → Ortalama = 23600₺\n"
         "Dikkat: Aykırı değerlerden (100000) çok etkilenir!",
         C_BLUE_BG),
        ("Medyan (Median)", "Değerler sıralandığında tam ortadaki değerdir.",
         "Sıralı değerlerin ortası: [3000, 4000, 5000, 6000, 100000] → Medyan = 5000₺",
         "Aykırı değerlerden etkilenmez. Bu yüzden maaş analizinde daha güvenilirdir.",
         C_GREEN_BG),
        ("Standart Sapma (Std Dev)", "Değerlerin ortalamadan ne kadar 'saptığını' ölçer.",
         "Formül:  σ = √[ Σ(xᵢ - X̄)² / n ]",
         "Düşük std → değerler birbirine yakın (homojen)\n"
         "Yüksek std → değerler birbirinden uzak (heterojen)",
         C_ORANGE_BG),
        ("Varyans (Variance)", "Standart sapmanın karesidir: σ²",
         "Formül:  σ² = Σ(xᵢ - X̄)² / n",
         "Standart sapmaya göre yorumlanması daha zordur ama matematiksel işlemlerde kullanışlıdır.",
         C_PURPLE_BG),
    ]

    for name, tanim, formul, yorum, bg in concepts:
        data = [
            [Paragraph(f"<b>{name}</b>", s['subsection'])],
            [Paragraph(tanim, s['info_body'])],
            [Paragraph(formul, s['formula'])],
            [Paragraph(yorum, s['info_body'])],
        ]
        tbl = Table(data, colWidths=[PAGE_W - 2*MARGIN])
        tbl.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), bg),
            ('PADDING', (0,0), (-1,-1), 8),
            ('LINEBEFORE', (0,0), (0,-1), 4, C_BLUE),
        ]))
        elems.append(tbl)
        elems.append(Spacer(1, 0.3*cm))

    # 6.2 Çarpıklık
    elems.append(Paragraph("6.2  Çarpıklık (Skewness) ve Basıklık (Kurtosis)", s['section']))

    sk_data = [
        ["Değer", "Ne Anlama Gelir?", "Gerçek Hayat Örneği"],
        ["Skewness = 0", "Dağılım tam simetrik. Ortalama = Medyan = Mod.", "İdeal zar atışı sonuçları"],
        ["Skewness > 0", "Sağa çarpık: Küçük değerler yoğun, büyük değerler seyrek.", "Maaş dağılımı (çoğu düşük, az sayıda çok yüksek)"],
        ["Skewness < 0", "Sola çarpık: Büyük değerler yoğun, küçük değerler seyrek.", "Sınav notları (çoğu yüksek, az sayıda düşük)"],
        ["Kurtosis = 0", "Normal dağılım. Ne çok sivri ne çok basık.", "Normal dağılım referansı"],
        ["Kurtosis > 0", "Sivri dağılım: Değerler merkeze yığılmış, kuyruklar ince.", "Finans verilerindeki ani şoklar"],
        ["Kurtosis < 0", "Basık dağılım: Değerler geniş alana yayılmış.", "Farklı yaş gruplarında oy dağılımı"],
    ]
    tbl = Table(sk_data, colWidths=[3.5*cm, 6*cm, PAGE_W - 2*MARGIN - 9.5*cm])
    tbl.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), C_BLUE),
        ('TEXTCOLOR', (0,0), (-1,0), C_WHITE),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 9),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [C_BLUE_BG, C_WHITE]),
        ('GRID', (0,0), (-1,-1), 0.5, C_BORDER),
        ('PADDING', (0,0), (-1,-1), 7),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    elems.append(tbl)
    elems.append(Spacer(1, 0.5*cm))

    # 6.3 Korelasyon
    elems.append(Paragraph("6.3  Korelasyon Analizi", s['section']))
    elems.append(Paragraph(
        "Korelasyon, iki değişken arasındaki doğrusal ilişkinin gücünü ve yönünü ölçer. "
        "Pearson korelasyon katsayısı (r) -1 ile +1 arasındadır:", s['body']))

    corr_data = [
        ["r değeri", "İlişki Türü", "Örnek"],
        ["+0.90 ile +1.0", "Çok güçlü pozitif", "Boy arttıkça kilo artar"],
        ["+0.60 ile +0.90", "Güçlü pozitif", "Deneyim arttıkça maaş artar"],
        ["+0.30 ile +0.60", "Orta pozitif", "Çalışma saati arttıkça proje sayısı artar"],
        ["0.00 ile +0.30", "Zayıf / bağımsız", "İsmin uzunluğu ile maaş"],
        ["-0.30 ile 0.00", "Zayıf negatif", ""],
        ["-0.60 ile -0.30", "Orta negatif", "İşe gidiş süresi arttıkça verimlilik azalır"],
        ["-1.0 ile -0.60", "Güçlü negatif", "Fiyat arttıkça talep azalır"],
    ]
    tbl2 = Table(corr_data, colWidths=[4*cm, 5*cm, PAGE_W - 2*MARGIN - 9*cm])
    tbl2.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), C_TEAL),
        ('TEXTCOLOR', (0,0), (-1,0), C_WHITE),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 9),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [C_GREEN_BG, C_WHITE]),
        ('GRID', (0,0), (-1,-1), 0.5, C_BORDER),
        ('PADDING', (0,0), (-1,-1), 7),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    elems.append(tbl2)
    elems.append(Spacer(1, 0.3*cm))

    elems += code_block("services/analyzer.py — get_correlation()", [
        "def get_correlation(df, method='pearson'):",
        "    numeric_df = df.select_dtypes(include=[np.number])",
        "",
        "    corr = numeric_df.corr(method='pearson')",
        "    # corr(method='pearson') → Pearson r katsayısını hesaplar",
        "    # Sonuç: NxN matris (N = sayısal sütun sayısı)",
        "    # Köşegen her zaman 1.0 (bir değişken kendisiyle tam korelasyon)",
        "",
        "    # Örnek çıktı:",
        "    # maas  deneyim  performans",
        "    # maas        1.00     0.31        0.21",
        "    # deneyim     0.31     1.00        0.45",
        "    # performans  0.21     0.45        1.00",
    ])

    # 6.4 Outlier
    elems.append(Paragraph("6.4  Outlier (Aykırı Değer) Tespiti", s['section']))
    elems.append(Paragraph(
        "Outlier, diğer değerlerden belirgin şekilde uzak olan veri noktasıdır. "
        "İki farklı yöntemle tespit edilir:", s['body']))

    # IQR
    elems.append(Paragraph("Yöntem 1: IQR (Interquartile Range — Çeyrekler Arası Açıklık)", s['subsection']))
    iqr_steps = [
        "Q1 = Verinin %25'lik noktası (1. çeyrek). Değerlerin %25'i bunun altındadır.",
        "Q3 = Verinin %75'lik noktası (3. çeyrek). Değerlerin %75'i bunun altındadır.",
        "IQR = Q3 - Q1  (Ortadaki %50'lik dilim)",
        "Alt Sınır = Q1 - 1.5 × IQR",
        "Üst Sınır = Q3 + 1.5 × IQR",
        "Bu sınırların dışındaki tüm değerler → OUTLIER",
    ]
    for i, step in enumerate(iqr_steps, 1):
        elems.append(Paragraph(f"  {i}. {step}", s['bullet']))

    elems += code_block("services/analyzer.py — IQR yöntemi", [
        "q1  = series.quantile(0.25)   # %25'lik değer",
        "q3  = series.quantile(0.75)   # %75'lik değer",
        "iqr = q3 - q1                 # Çeyrekler arası açıklık",
        "",
        "lower_bound = q1 - 1.5 * iqr  # Alt sınır",
        "upper_bound = q3 + 1.5 * iqr  # Üst sınır",
        "",
        "# Alt ve üst sınırların dışındaki değerler outlier",
        "iqr_outliers = series[(series < lower_bound) | (series > upper_bound)]",
    ])

    elems.append(Paragraph("Yöntem 2: Z-Score", s['subsection']))
    elems.append(Paragraph(
        "Bir değerin ortalamadan kaç standart sapma uzakta olduğunu hesaplar. "
        "Eşik değer genellikle 3'tür: yani ortalamadan 3 standart sapma uzaktaki değerler outlier kabul edilir.", s['body']))

    elems += code_block("services/analyzer.py — Z-Score yöntemi", [
        "from scipy import stats",
        "",
        "z_scores = np.abs(stats.zscore(series))",
        "# zscore = (değer - ortalama) / standart_sapma",
        "# np.abs → negatif değerleri pozitife çevirir",
        "",
        "# Örnek: Ortalama maaş = 5000, std = 1000",
        "# 8500 değeri için: z = (8500-5000)/1000 = 3.5 → OUTLIER",
        "# 6200 değeri için: z = (6200-5000)/1000 = 1.2 → Normal",
        "",
        "zscore_outliers = series[z_scores > 3]  # Eşik: 3",
    ])

    elems += info_box(
        "Hangi Yöntemi Kullanmalı?",
        "IQR yöntemi: Dağılım normal olmasa bile çalışır. Küçük veri setleri için uygundur. "
        "Maaş, fiyat gibi çarpık dağılımlar için tercih edilir.  ||  "
        "Z-Score yöntemi: Verinin normal dağıldığı varsayımına dayanır. "
        "Büyük veri setlerinde daha güvenilirdir. Her iki yöntemi birlikte kullanmak en sağlıklı sonucu verir.",
        C_YELLOW_BG, C_ORANGE
    )

    elems.append(PageBreak())
    return elems


# ── BÖLÜM 7: FRONTEND ────────────────────────────────────────────────────────
def build_section7(s):
    elems = []
    elems += chapter_header("BÖLÜM 7", "Frontend — React Kullanıcı Arayüzü", color=C_PURPLE)

    elems.append(Paragraph("7.1  App.jsx — Ana Bileşen ve State Yönetimi", s['section']))
    elems.append(Paragraph(
        "React uygulamasının merkezi dosyasıdır. 'State' kavramı, bileşenin o an hangi verileri "
        "tuttuğunu ifade eder. State değiştiğinde React otomatik olarak ekranı günceller.", s['body']))

    elems += code_block("frontend-data-analysis/src/App.jsx — State tanımları", [
        "const [uploadInfo, setUploadInfo] = useState(null);",
        "// Yüklenen dosyanın ID'si ve orijinal adı",
        "",
        "const [analysis, setAnalysis]     = useState(null);",
        "// Backend'den gelen analiz sonuçları (istatistikler, outlier'lar, vs.)",
        "",
        "const [charts, setCharts]         = useState(null);",
        "// Grafiklerin base64 stringleri",
        "",
        "const [loading, setLoading]       = useState(false);",
        "// true ise 'Analiz yapılıyor...' dönen çarkı göster",
        "",
        "const [error, setError]           = useState(null);",
        "// Hata mesajı varsa kırmızı kutuda göster",
    ])

    elems += code_block("frontend-data-analysis/src/App.jsx — Dosya yüklenince çalışan fonksiyon", [
        "const handleUploadSuccess = async (info) => {",
        "    setUploadInfo(info);          // Dosya bilgisini kaydet",
        "    setLoading(true);             // Yükleniyor animasyonunu başlat",
        "",
        "    // İki API isteğini AYNI ANDA gönder (paralel)",
        "    const [analysisRes, chartsRes] = await Promise.all([",
        "        analyzeFile(info.fileId),  // GET /api/analyze/...",
        "        getCharts(info.fileId),    // GET /api/charts/...",
        "    ]);",
        "    // Promise.all: ikisi de bitince devam et",
        "    // Sıralı bekleseydi 2x daha uzun sürerdi",
        "",
        "    setAnalysis(analysisRes.data); // Analiz sonuçlarını state'e yaz",
        "    setCharts(chartsRes.data);     // Grafikleri state'e yaz",
        "    setLoading(false);             // Animasyonu kapat",
        "};",
    ])

    elems.append(Paragraph("7.2  utils/api.js — Backend ile İletişim", s['section']))
    elems.append(Paragraph(
        "Tüm HTTP isteklerini tek dosyada toplar. Bu sayede backend URL'si değişirse "
        "sadece bu dosyayı güncellemek yeterlidir.", s['body']))

    elems += code_block("frontend-data-analysis/src/utils/api.js", [
        "import axios from 'axios';",
        "// axios: fetch API'nin daha gelişmiş alternatifi",
        "// package.json'da proxy: 'http://localhost:5000' ayarı sayesinde",
        "// '/api/...' istekleri otomatik olarak Flask'a yönlenir",
        "",
        "export const uploadFile = (file) => {",
        "    const formData = new FormData();",
        "    formData.append('file', file);  // Dosyayı form verisi olarak ekle",
        "    return axios.post('/api/upload', formData, {",
        "        headers: { 'Content-Type': 'multipart/form-data' }",
        "    });",
        "};",
        "",
        "export const analyzeFile = (fileId) =>",
        "    axios.get(`/api/analyze/${fileId}`);",
        "",
        "export const exportPdf = async (fileId, originalName) => {",
        "    const res = await axios.post(`/api/export/pdf/${fileId}`,",
        "        { original_name: originalName },",
        "        { responseType: 'blob' }  // Binary PDF verisi al",
        "    );",
        "    // Tarayıcıda indirme başlat:",
        "    const url = URL.createObjectURL(res.data);",
        "    const a   = document.createElement('a');",
        "    a.href = url; a.download = 'rapor.pdf'; a.click();",
        "};",
    ])

    elems.append(Paragraph("7.3  Bileşenler (Components)", s['section']))
    components = [
        ("FileUpload.jsx", "react-dropzone kütüphanesi kullanır. Dosyayı sürükle-bırak veya tıklayarak seç. "
         "Seçilince uploadFile() API'sini çağırır ve file_id'yi üst bileşene iletir."),
        ("SummaryPanel.jsx", "analysis.summary verisini gösterir: satır/sütun sayısı, eksik değerler, "
         "sütun türleri ve ilk 10 satırın önizleme tablosu."),
        ("StatsPanel.jsx", "analysis.descriptive_stats ve analysis.outliers verilerini tablolar halinde gösterir. "
         "Her sütun için ortalama, std, min, max, çarpıklık ve outlier sayısı yer alır."),
        ("CorrelationPanel.jsx", "analysis.correlation.matrix verisini ısı haritası şeklinde renklendirilmiş "
         "tablo olarak gösterir. Yüksek korelasyonlar koyu renk alır."),
        ("ChartsPanel.jsx", "charts state'indeki base64 grafiklerini img etiketi olarak render eder. "
         "Grafik türünü secme, büyütme gibi etkilesimler içerir."),
    ]
    for comp, desc in components:
        row = Table(
            [[Paragraph(f"<b>{comp}</b>", ParagraphStyle('Comp', fontSize=9,
                fontName='CourierNew-Bold', textColor=C_PURPLE, leading=14)),
              Paragraph(desc, s['info_body'])]],
            colWidths=[4.5*cm, PAGE_W - 2*MARGIN - 4.5*cm]
        )
        row.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (0,0), C_PURPLE_BG),
            ('BACKGROUND', (1,0), (1,0), C_LIGHT),
            ('PADDING', (0,0), (-1,-1), 7),
            ('VALIGN', (0,0), (-1,-1), 'TOP'),
            ('LINEBEFORE', (0,0), (0,-1), 3, C_PURPLE),
        ]))
        elems.append(row)
        elems.append(Spacer(1, 0.2*cm))

    elems.append(PageBreak())
    return elems


# ── BÖLÜM 8: VERİ AKIŞI ──────────────────────────────────────────────────────
def build_section8(s):
    elems = []
    elems += chapter_header("BÖLÜM 8", "Veri Akışı — Dosya Yüklemeden PDF'e", color=C_DARK)

    elems.append(Paragraph(
        "Kullanıcının bir dosya seçmesinden PDF indirilmesine kadar geçen süreçte neler olduğunu "
        "adım adım izleyelim:", s['body']))
    elems.append(Spacer(1, 0.3*cm))

    flow_steps = [
        ("1", "Kullanıcı Dosya Seçer",
         "React'teki FileUpload bileşeni devreye girer. react-dropzone, sürüklenen veya "
         "seçilen dosyayı yakalar. handleUploadSuccess() fonksiyonu tetiklenir.",
         C_BLUE),
        ("2", "POST /api/upload",
         "axios.post() ile FormData içinde dosya Flask'a gönderilir. "
         "Content-Type: multipart/form-data başlığı binary dosyayı taşır.",
         C_TEAL),
        ("3", "Flask Dosyayı Kaydeder",
         "routes/upload.py → uuid4().hex ile benzersiz isim üretilir. "
         "Dosya uploads/ klasörüne kaydedilir. Cevap: {file_id: '...'} JSON.",
         C_ORANGE),
        ("4", "GET /api/analyze/{file_id} + GET /api/charts/{file_id}",
         "React iki isteği aynı anda (Promise.all) gönderir. "
         "İlki istatistikleri, ikincisi grafikleri ister.",
         C_BLUE),
        ("5", "Pandas Veriyi İşler",
         "services/analyzer.py dosyayı okur (pd.read_csv/excel/json). "
         "Ortalama, std, korelasyon, outlier hesaplamaları yapılır. "
         "Tüm sonuçlar Python dict olarak döndürülür.",
         C_TEAL),
        ("6", "Matplotlib Grafikleri Üretir",
         "services/chart_generator.py her grafik türü için figure oluşturur. "
         "Her figure base64 PNG string'e dönüştürülür. "
         "Tüm string'ler JSON içinde gönderilir.",
         C_PURPLE),
        ("7", "React Ekranı Günceller",
         "setAnalysis() ve setCharts() state'leri güncellenir. "
         "React otomatik olarak ilgili bileşenleri yeniden render eder. "
         "Sekmeler, tablolar ve grafikler görünür hale gelir.",
         C_ORANGE),
        ("8", "Kullanıcı PDF İndir'e Tıklar",
         "POST /api/export/pdf/{file_id} isteği gönderilir. "
         "Flask tüm analizi tekrar çalıştırır ve grafikleri üretir.",
         C_BLUE),
        ("9", "ReportLab PDF Oluşturur",
         "services/pdf_exporter.py tabloları, grafikleri ve metinleri birleştirir. "
         "A4 boyutunda PDF dosyası exports/ klasörüne kaydedilir.",
         C_TEAL),
        ("10", "Dosya İndirilir",
         "Flask send_file() ile PDF'i binary olarak gönderir. "
         "React responseType:'blob' ile alır, URL.createObjectURL ile indirme başlatır.",
         C_ORANGE),
    ]

    for num, title, desc, color in flow_steps:
        row = Table(
            [[Paragraph(f"<b>{num}</b>", ParagraphStyle('FN', fontSize=14,
                textColor=C_WHITE, fontName='Arial-Bold', alignment=TA_CENTER, leading=20)),
              Paragraph(f"<b>{title}</b><br/>{desc}", s['body'])]],
            colWidths=[1.2*cm, PAGE_W - 2*MARGIN - 1.2*cm]
        )
        row.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (0,0), color),
            ('BACKGROUND', (1,0), (1,0), C_LIGHT),
            ('PADDING', (0,0), (-1,-1), 8),
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ]))
        elems.append(row)
        if int(num) < 10:
            connector = Table([[Paragraph("↓", ParagraphStyle('Arrow', fontSize=14,
                textColor=C_BORDER, fontName='Arial-Bold', alignment=TA_CENTER, leading=18))]],
                colWidths=[PAGE_W - 2*MARGIN])
            connector.setStyle(TableStyle([('PADDING',(0,0),(-1,-1),0)]))
            elems.append(connector)

    elems.append(PageBreak())
    return elems


# ── BÖLÜM 9: KURULUM ──────────────────────────────────────────────────────────
def build_section9(s):
    elems = []
    elems += chapter_header("BÖLÜM 9", "Nasıl Çalıştırılır?", color=C_TEAL)

    elems.append(Paragraph("9.1  Gereksinimler", s['section']))

    reqs = [
        ["Gereksinim", "Sürüm", "İndirme / Kontrol"],
        ["Python",     "3.10+",  "python --version"],
        ["Node.js",    "18+",    "node --version"],
        ["npm",        "9+",     "npm --version"],
        ["Git",        "İsteğe bağlı", "Kaynak kod yönetimi için"],
    ]
    tbl = Table(reqs, colWidths=[4*cm, 3*cm, PAGE_W - 2*MARGIN - 7*cm])
    tbl.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), C_TEAL),
        ('TEXTCOLOR', (0,0), (-1,0), C_WHITE),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 9.5),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [C_GREEN_BG, C_WHITE]),
        ('GRID', (0,0), (-1,-1), 0.5, C_BORDER),
        ('PADDING', (0,0), (-1,-1), 8),
    ]))
    elems.append(tbl)
    elems.append(Spacer(1, 0.5*cm))

    elems.append(Paragraph("9.2  Backend'i Başlatma", s['section']))
    elems += code_block("Terminal 1 — Backend", [
        "# 1. Proje klasörüne git",
        "cd Desktop/project/data-analysis-platform/backend-data-analysis",
        "",
        "# 2. Virtual environment oluştur (sadece ilk seferinde)",
        "python -m venv .venv",
        "",
        "# 3. Virtual environment'ı aktifleştir",
        ".venv\\Scripts\\activate          # Windows",
        "source .venv/bin/activate        # Mac/Linux",
        "",
        "# 4. Paketleri kur (sadece ilk seferinde)",
        "pip install -r requirements.txt",
        "",
        "# 5. Flask sunucusunu başlat",
        "python app.py",
        "# → http://localhost:5000 adresinde çalışır",
        "# → CTRL+C ile durdurulur",
    ])

    elems.append(Paragraph("9.3  Frontend'i Başlatma", s['section']))
    elems += code_block("Terminal 2 — Frontend (ayrı terminal)", [
        "# 1. Frontend klasörüne git",
        "cd Desktop/project/data-analysis-platform/frontend-data-analysis",
        "",
        "# 2. Node paketlerini kur (sadece ilk seferinde)",
        "npm install",
        "",
        "# 3. React geliştirme sunucusunu başlat",
        "npm start",
        "# → Tarayıcı otomatik açılır: http://localhost:3000",
        "# → Backend'e proxy: package.json'da tanımlı (port 5000)",
        "# → CTRL+C ile durdurulur",
    ])

    elems += info_box(
        "Ya da: Tek Tıkla Başlatma",
        "Proje kök klasöründeki start_backend.bat ve start_frontend.bat dosyalarına çift tıklarsanız "
        "terminal açılır, paketler kurulur ve sunucular otomatik başlar. "
        "Windows kullanıcıları için en kolay yöntemdir.",
        C_YELLOW_BG, C_ORANGE
    )

    elems.append(Paragraph("9.4  Hızlı Test", s['section']))
    elems += code_block("Uygulama çalışıyor mu? — API sağlık kontrolü", [
        "# Tarayıcıda veya terminalde:",
        "curl http://localhost:5000/api/health",
        "",
        "# Beklenen cevap:",
        '# {"message": "Data Analysis Platform API", "status": "ok"}',
    ])

    elems.append(Spacer(1, 0.5*cm))

    # Kapanış
    kapak_data = [[Paragraph(
        "<b>Bu doküman hakkında</b><br/><br/>"
        "Bu PDF, Veri Analizi Platformu projesinin tüm bileşenlerini sıfır bilgiyle başlayan "
        "birine anlatmak amacıyla hazırlanmıştır. Kodun ne yaptığını değil, neden öyle yazıldığını "
        "ve temel kavramların matematiksel anlamını açıklamayı hedeflemiştir.<br/><br/>"
        "Flask + React + Pandas + Matplotlib + ReportLab  —  Nisan 2026",
        ParagraphStyle('Closing', fontSize=9.5, textColor=C_WHITE, fontName='Arial',
                       alignment=TA_CENTER, leading=16))]]
    tbl_k = Table(kapak_data, colWidths=[PAGE_W - 2*MARGIN])
    tbl_k.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), C_DARK),
        ('PADDING', (0,0), (-1,-1), 20),
    ]))
    elems.append(tbl_k)
    return elems


# ── BÖLÜM 10: YENİ ÖZELLİKLER ────────────────────────────────────────────────
def build_section10(s):
    elems = []
    elems += chapter_header("BÖLÜM 10", "Yeni Özellikler ve Güncellemeler", color=colors.HexColor('#B71C1C'))

    elems.append(Paragraph(
        "Projenin ilk sürümünden sonra dört önemli özellik eklendi. Bu bölüm her birini, "
        "neden gerekli olduğunu ve nasıl çalıştığını adım adım açıklar.",
        s['body']))
    elems.append(Spacer(1, 0.3*cm))

    # ── 10.1 KARANLIK / AYDINLIK MOD ─────────────────────────────────────────
    elems.append(Paragraph("10.1  Karanlık / Aydınlık Mod (Dark / Light Mode)", s['section']))
    elems.append(Paragraph(
        "Kullanıcılar header'daki güneş/ay butonuyla tema değiştirebilir. "
        "Seçilen tema tarayıcı belleğine (localStorage) kaydedildiği için sayfa yenilense bile kaybolmaz.",
        s['body']))

    elems += info_box(
        "CSS Değişkenleri (Custom Properties) Nedir?",
        "--bg, --accent gibi --ile başlayan tanımlamalara CSS değişkeni denir. "
        "Bir rengi 50 farklı yerde kullanmak yerine bir kez tanımlayıp her yerde o değişkeni kullanırsınız. "
        "Tema değiştirmek istediğinizde sadece o değişkenin değerini güncellemeniz yeterlidir.",
        C_BLUE_BG, C_BLUE
    )

    elems += code_block("frontend/src/styles/global.css — Tema değişkenleri", [
        "/* KARANLIK TEMA — varsayılan */",
        "[data-theme='dark'] {",
        "  --bg:       #0f0f1a;   /* Sayfa arka planı */",
        "  --bg-card:  #1a1a2e;   /* Kart arka planı  */",
        "  --text:     #e2e8f0;   /* Yazı rengi        */",
        "  --border:   #2d3748;   /* Çizgi/kenarlık    */",
        "  --accent:   #4f8ef7;   /* Mavi vurgu rengi  */",
        "}",
        "",
        "/* AYDINLIK TEMA */",
        "[data-theme='light'] {",
        "  --bg:       #f0f4f8;   /* Açık gri arka plan */",
        "  --bg-card:  #ffffff;   /* Beyaz kart          */",
        "  --text:     #1a202c;   /* Koyu yazı           */",
        "  --border:   #cbd5e1;   /* Açık kenarlık       */",
        "  --accent:   #1d6fd8;   /* Koyu mavi vurgu     */",
        "}",
    ])

    elems += code_block("frontend/src/App.jsx — Tema yönetimi", [
        "// useState ile başlangıç temasını localStorage'dan oku",
        "const [theme, setTheme] = useState(",
        "  () => localStorage.getItem('dap-theme') || 'dark'",
        ");",
        "",
        "// Tema değişince <html> elementinin data-theme özelliğini güncelle",
        "useEffect(() => {",
        "  document.documentElement.setAttribute('data-theme', theme);",
        "  localStorage.setItem('dap-theme', theme);",
        "}, [theme]);",
        "",
        "// Buton: dark ise light'a geç, light ise dark'a geç",
        "const toggleTheme = () => setTheme(t => t === 'dark' ? 'light' : 'dark');",
        "",
        "// Header'da buton",
        "<button className='theme-toggle' onClick={toggleTheme}>",
        "  {theme === 'dark' ? <Sun size={17}/> : <Moon size={17}/>}",
        "</button>",
    ])

    elems.append(Spacer(1, 0.3*cm))

    # ── 10.2 TR/EN DİL DESTEĞİ ────────────────────────────────────────────────
    elems.append(Paragraph("10.2  Türkçe / İngilizce Dil Desteği (i18n)", s['section']))
    elems.append(Paragraph(
        "Arayüzdeki tüm metinler ve indirilen PDF raporu iki dilde sunulabilir. "
        "Header'daki TR | EN butonlarıyla anlık değiştirilebilir.",
        s['body']))

    elems += code_block("frontend/src/App.jsx — Dil metinleri sözlüğü (kısaltılmış)", [
        "const UI = {",
        "  tr: {",
        "    appTitle:   'Veri Analizi Platformu',",
        "    pdfBtn:     'PDF Indir',",
        "    analyzing:  'Analiz yapiliyor...',",
        "    rows:       'satir',",
        "    // ... diğer metinler",
        "  },",
        "  en: {",
        "    appTitle:   'Data Analysis Platform',",
        "    pdfBtn:     'Download PDF',",
        "    analyzing:  'Analyzing...',",
        "    rows:       'rows',",
        "    // ... diğer metinler",
        "  },",
        "};",
        "",
        "// Kullanım: her metni doğrudan UI[lang].key ile al",
        "const ui = UI[lang];",
        "<h1>{ui.appTitle}</h1>",
        "<button>{ui.pdfBtn}</button>",
    ])

    elems += code_block("backend/services/pdf_exporter.py — PDF çeviri sözlüğü (kısaltılmış)", [
        "TRANSLATIONS = {",
        "  'tr': {",
        "    'report_title':   'Veri Analizi Raporu',",
        "    'dataset_summary':'Veri Seti Özeti',",
        "    'outlier_title':  'Aykiri Deger Tespiti',",
        "    'charts_title':   'Grafikler',",
        "    # ... tüm metinler",
        "  },",
        "  'en': {",
        "    'report_title':   'Data Analysis Report',",
        "    'dataset_summary':'Dataset Summary',",
        "    'outlier_title':  'Outlier Detection',",
        "    'charts_title':   'Charts',",
        "    # ... tüm metinler",
        "  },",
        "}",
        "",
        "def generate_pdf(analysis_result, charts, filename,",
        "                 export_folder, lang='tr'):",
        "    t = TRANSLATIONS.get(lang, TRANSLATIONS['tr'])",
        "    # t['report_title'] artık seçilen dile göre gelir",
    ])

    elems.append(Spacer(1, 0.3*cm))

    # ── 10.3 PDF TÜRKÇE KARAKTER ─────────────────────────────────────────────
    elems.append(Paragraph("10.3  PDF'de Türkçe Karakter Sorunu ve Çözümü", s['section']))
    elems.append(Paragraph(
        "ReportLab'ın yerleşik fontları (Helvetica, Courier) yalnızca temel Latin karakterlerini "
        "destekler. Türkçeye özgü ğ, ü, ş, ı, ö, ç harfleri bu fontlarda yoktur — "
        "bu yüzden PDF'de bozuk kutu karakterleri görünür.",
        s['body']))

    problem_solution = [
        ["SORUN", "ÇÖZÜM"],
        ["ReportLab varsayılan fontları (Helvetica, Courier) "
         "yalnızca temel Latin karakterlerini tanır.",
         "Windows sistem fontları (Arial, Courier New) TTF formatında kayıt altına alınır."],
        ["Türkçe karakter içeren metinler '□' (boş kutu) olarak görünür.",
         "TTFont sınıfıyla arial.ttf ve arialbd.ttf dosyaları pdfmetrics'e kaydedilir."],
        ["HTTP başlığında (Content-Disposition) Türkçe karakter dosya adını bozar.",
         "RFC 5987 standardıyla UTF-8 kodlamalı başlık gönderilir, ASCII fallback eklenir."],
    ]
    tbl = Table(problem_solution, colWidths=[(PAGE_W-2*MARGIN)/2, (PAGE_W-2*MARGIN)/2])
    tbl.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#B71C1C')),
        ('TEXTCOLOR', (0,0), (-1,0), C_WHITE),
        ('FONTNAME', (0,0), (-1,0), 'Arial-Bold'),
        ('FONTNAME', (0,1), (-1,-1), 'Arial'),
        ('FONTSIZE', (0,0), (-1,-1), 9),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.HexColor('#FFEBEE'), C_WHITE]),
        ('GRID', (0,0), (-1,-1), 0.5, C_BORDER),
        ('PADDING', (0,0), (-1,-1), 8),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    elems.append(tbl)
    elems.append(Spacer(1, 0.3*cm))

    elems += code_block("backend/services/pdf_exporter.py — Font kaydı", [
        "from reportlab.pdfbase import pdfmetrics",
        "from reportlab.pdfbase.ttfonts import TTFont",
        "",
        "FONTS_DIR = r'C:\\Windows\\Fonts'",
        "",
        "# TTF fontları ReportLab'a kaydet",
        "pdfmetrics.registerFont(TTFont('ReportArial',",
        "    os.path.join(FONTS_DIR, 'arial.ttf')))",
        "pdfmetrics.registerFont(TTFont('ReportArial-Bold',",
        "    os.path.join(FONTS_DIR, 'arialbd.ttf')))",
        "",
        "# Artık ParagraphStyle içinde bu font adlarını kullanabiliriz:",
        "ParagraphStyle('BaslikStil', fontName='ReportArial-Bold', fontSize=14)",
        "ParagraphStyle('MetinStil',  fontName='ReportArial',      fontSize=10)",
    ])

    elems += code_block("backend/routes/export.py — RFC 5987 dosya adı başlığı", [
        "from urllib.parse import quote",
        "import unicodedata, re",
        "",
        "def _safe_filename(name):",
        "    # 'çalışanlar' -> 'calisanlar'",
        "    tr_map = str.maketrans('çğıöşüÇĞİÖŞÜ', 'cgiosuCGIOSU')",
        "    name = name.translate(tr_map)",
        "    return re.sub(r'[^\\w\\-.]', '_', name)",
        "",
        "# HTTP başlığında hem ASCII fallback hem UTF-8 tam ad",
        "friendly      = f'analiz_rapor_{_safe_filename(base)}.pdf'",
        "friendly_utf8 = f'analiz_rapor_{base}.pdf'",
        "encoded = quote(friendly_utf8, safe='')",
        "",
        "response.headers['Content-Disposition'] = (",
        "    f'attachment; filename=\"{friendly}\"; '",
        "    f\"filename*=UTF-8''{encoded}\"",
        ")",
        "# Tarayıcı önce filename* okur (UTF-8 tam ad),",
        "# desteklemiyorsa filename'e (ASCII) düşer.",
    ])

    elems.append(Spacer(1, 0.3*cm))

    # ── 10.4 DOSYA ADI SORUNU ────────────────────────────────────────────────
    elems.append(Paragraph("10.4  İndirilen PDF'in Adı 'anonymous' Görünme Sorunu", s['section']))
    elems.append(Paragraph(
        "Bazı tarayıcılar, JavaScript ile oluşturulan anchor elementini DOM'a eklemeden "
        "çağrılan click() metodunda download özelliğini dikkate almaz. "
        "Bu durumda tarayıcı kendi ürettiği geçici bir ad kullanır (genellikle 'anonymous' veya 'download').",
        s['body']))

    elems += code_block("frontend/src/utils/api.js — Güvenli indirme yöntemi", [
        "// YANLIŞ: link DOM'a eklenmeden tıklanıyor",
        "const link = document.createElement('a');",
        "link.href = blobUrl;",
        "link.download = 'dosya.pdf';",
        "link.click();  // Bazı tarayıcılar bu durumda adı görmezden gelir!",
        "",
        "// DOĞRU: önce DOM'a ekle, tıkla, sonra kaldır",
        "document.body.appendChild(link);  // Tarayıcı artık download niteliğini görür",
        "link.click();",
        "document.body.removeChild(link);",
        "setTimeout(() => URL.revokeObjectURL(blobUrl), 1500);",
        "// setTimeout: indirme başlamadan URL silinmesin",
        "",
        "// EKSTRA: Content-Disposition başlığından da dosya adını oku",
        "function _filenameFromHeader(header) {",
        "  // filename*=UTF-8''analiz_rapor_veri.pdf  (RFC 5987)",
        "  const utf8Match = header?.match(/filename\\*=UTF-8''([^;]+)/i);",
        "  if (utf8Match) return decodeURIComponent(utf8Match[1].trim());",
        "  // filename=\"analiz_rapor_veri.pdf\"  (klasik)",
        "  const plain = header?.match(/filename=\"?([^\";\\n]+)\"?/i);",
        "  return plain ? plain[1].trim() : null;",
        "}",
    ])

    elems.append(PageBreak())

    # ── 10.5 GENİŞ TEST VERİSİ ───────────────────────────────────────────────
    elems.append(Paragraph("10.5  Geniş Test Verisi (2000 Satır, 17 Sütun)", s['section']))
    elems.append(Paragraph(
        "Projeyi daha gerçekçi senaryolarda test etmek için ikinci bir test dosyası oluşturuldu: "
        "test_genis_veri.csv. İlk testten daha fazla sütun, daha fazla kategorik alan "
        "ve farklı outlier senaryoları içerir.",
        s['body']))

    cols_data = [
        ["Sütun Adı", "Türü", "Açıklama"],
        ["calisan_id",       "Sayısal",   "3001'den başlayan kimlik numarası"],
        ["yas",              "Sayısal",   "20-67 yaş aralığı, deneyimle korelasyonlu"],
        ["cinsiyet",         "Kategorik", "Erkek / Kadin"],
        ["egitim",           "Kategorik", "5 seviye: Lise'den Doktora'ya"],
        ["departman",        "Kategorik", "7 departman"],
        ["sehir",            "Kategorik", "7 şehir, İstanbul en yoğun"],
        ["calisma_durumu",   "Kategorik", "Tam/Yarı Zamanli / Sozlesmeli"],
        ["performans_notu",  "Kategorik", "A/B/C/D harf notu"],
        ["deneyim_yil",      "Sayısal",   "0-35 yıl, üstel dağılım"],
        ["maas",             "Sayısal",   "Deneyimle korelasyonlu + 8 aykırı değer"],
        ["bonus",            "Sayısal",   "Maaşın %5-20'si"],
        ["performans_puani", "Sayısal",   "20-100 arası puan"],
        ["memnuniyet",       "Sayısal",   "1.0-5.0 arası memnuniyet skoru"],
        ["calisma_saati",    "Sayısal",   "Haftalık saat + 5 aykırı değer (95-130)"],
        ["tamamlanan_proje", "Sayısal",   "Deneyimle korelasyonlu"],
        ["egitim_sayisi",    "Sayısal",   "Poisson dağılımlı eğitim sayısı"],
        ["izin_gunu",        "Sayısal",   "Yıllık izin günü sayısı"],
    ]
    tbl2 = Table(cols_data, colWidths=[4*cm, 2.8*cm, PAGE_W-2*MARGIN-6.8*cm])
    tbl2.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#37474F')),
        ('TEXTCOLOR', (0,0), (-1,0), C_WHITE),
        ('FONTNAME', (0,0), (-1,0), 'Arial-Bold'),
        ('FONTNAME', (0,1), (-1,-1), 'Arial'),
        ('FONTSIZE', (0,0), (-1,-1), 8.5),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.HexColor('#ECEFF1'), C_WHITE]),
        ('GRID', (0,0), (-1,-1), 0.4, C_BORDER),
        ('PADDING', (0,0), (-1,-1), 6),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    elems.append(tbl2)
    elems.append(Spacer(1, 0.4*cm))

    elems += info_box(
        "Neden Kasıtlı Outlier Eklendi?",
        "Gerçek veri setlerinde hatalı girişler, ayrıcalıklı durumlar veya ölçüm hataları "
        "her zaman vardır. Test verisine 8 adet çok yüksek maaş (90k-180k), "
        "5 adet aşırı çalışma saati (95-130h) ve %5 oranında eksik değer kasıtlı eklendi. "
        "Bu sayede platform hem normal hem de uç senaryolarda doğru sonuç verip vermediği test edildi.",
        C_YELLOW_BG, C_ORANGE
    )

    # Kapanış kutusu
    kapak_data = [[Paragraph(
        "<b>Özet: Neler Eklendi?</b><br/><br/>"
        "1. Karanlık / Aydınlık mod — CSS değişkenleri + localStorage ile<br/>"
        "2. Türkçe / İngilizce arayüz ve PDF raporu — çeviri sözlüğü ile<br/>"
        "3. PDF Türkçe karakter sorunu — Windows TTF font kaydı ile<br/>"
        "4. Dosya adı 'anonymous' sorunu — DOM append + RFC 5987 header ile<br/>"
        "5. Geniş test verisi — 2000 satır, 17 sütun, kasıtlı outlier ve eksik değerler<br/><br/>"
        "Flask + React + Pandas + Matplotlib + ReportLab  —  Nisan 2026",
        ParagraphStyle('Closing2', fontSize=9.5, textColor=C_WHITE, fontName='Arial',
                       alignment=TA_CENTER, leading=18))]]
    tbl_k = Table(kapak_data, colWidths=[PAGE_W - 2*MARGIN])
    tbl_k.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), C_DARK),
        ('PADDING', (0,0), (-1,-1), 22),
    ]))
    elems.append(tbl_k)
    return elems


# ── ANA FONKSİYON ─────────────────────────────────────────────────────────────
def main():
    doc = SimpleDocTemplate(
        OUTPUT,
        pagesize=A4,
        leftMargin=MARGIN, rightMargin=MARGIN,
        topMargin=MARGIN,  bottomMargin=1.8*cm,
        title="Veri Analizi Platformu — Detaylı Rehber",
        author="Data Analysis Platform",
        subject="Kod Rehberi ve Sunum Dökümanı",
    )

    s = build_styles()
    story = []

    story += build_cover(s)
    story += build_toc(s)
    story += build_section1(s)
    story += build_section2(s)
    story += build_section3(s)
    story += build_section4(s)
    story += build_section5(s)
    story += build_section6(s)
    story += build_section7(s)
    story += build_section8(s)
    story += build_section9(s)
    story += build_section10(s)

    doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
    print(f"PDF olusturuldu: {OUTPUT}")


if __name__ == '__main__':
    main()
