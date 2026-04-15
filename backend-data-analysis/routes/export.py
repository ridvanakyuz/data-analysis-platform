import os
import re
import unicodedata
from urllib.parse import quote
from flask import Blueprint, request, jsonify, send_file, current_app, make_response
from services.analyzer import load_dataframe, run_full_analysis
from services.chart_generator import generate_all_charts
from services.pdf_exporter import generate_pdf

export_bp = Blueprint('export', __name__)


def _get_filepath(file_id: str) -> str | None:
    path = os.path.join(current_app.config['UPLOAD_FOLDER'], file_id)
    return path if os.path.exists(path) else None


def _safe_filename(name: str) -> str:
    """
    Dosya adını HTTP header'ında güvenle kullanılabilir hale getirir.
    Türkçe karakterleri ASCII karşılıklarıyla değiştirir.
    """
    tr_map = str.maketrans('çğıöşüÇĞİÖŞÜ', 'cgiosuCGIOSU')
    name = name.translate(tr_map)
    # Kalan non-ASCII karakterleri normalize et
    name = unicodedata.normalize('NFKD', name)
    name = name.encode('ascii', 'ignore').decode('ascii')
    # Boşluk ve özel karakterleri alt çizgiyle değiştir
    name = re.sub(r'[^\w\-.]', '_', name)
    return name.strip('_') or 'rapor'


@export_bp.route('/export/pdf/<file_id>', methods=['POST'])
def export_pdf(file_id: str):
    filepath = _get_filepath(file_id)
    if not filepath:
        return jsonify({'error': 'Dosya bulunamadı'}), 404

    body = request.get_json(silent=True) or {}
    original_name = body.get('original_name', file_id)
    lang = body.get('lang', 'tr')
    if lang not in ('tr', 'en'):
        lang = 'tr'

    try:
        analysis_result = run_full_analysis(filepath)
        df = load_dataframe(filepath)
        charts = generate_all_charts(df)
        pdf_path = generate_pdf(
            analysis_result, charts,
            filename=original_name,
            export_folder=current_app.config['EXPORT_FOLDER'],
            lang=lang,
        )

        # ── Dosya adı oluştur ─────────────────────────────────────────────
        suffix    = 'report' if lang == 'en' else 'rapor'
        base_raw  = original_name.rsplit('.', 1)[0]          # uzantısız orijinal ad
        base_safe = _safe_filename(base_raw)                 # ASCII-güvenli versiyon
        friendly  = f"analiz_{suffix}_{base_safe}.pdf"      # header için ASCII
        friendly_utf8 = f"analiz_{suffix}_{base_raw}.pdf"   # kullanıcıya gösterilecek

        # ── Yanıt oluştur ─────────────────────────────────────────────────
        response = make_response(send_file(
            pdf_path,
            mimetype='application/pdf',
        ))
        # RFC 5987: Hem ASCII fallback hem UTF-8 adı
        encoded = quote(friendly_utf8, safe='')
        response.headers['Content-Disposition'] = (
            f'attachment; filename="{friendly}"; '
            f"filename*=UTF-8''{encoded}"
        )
        # CORS için header'ı açık et
        response.headers['Access-Control-Expose-Headers'] = 'Content-Disposition'
        return response

    except Exception as e:
        return jsonify({'error': str(e)}), 500
