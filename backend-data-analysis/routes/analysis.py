import os
from flask import Blueprint, request, jsonify, current_app
from services.analyzer import load_dataframe, run_full_analysis
from services.chart_generator import (
    generate_all_charts, histogram, scatter_plot, bar_chart
)

analysis_bp = Blueprint('analysis', __name__)


def _get_filepath(file_id: str) -> str | None:
    path = os.path.join(current_app.config['UPLOAD_FOLDER'], file_id)
    return path if os.path.exists(path) else None


@analysis_bp.route('/analyze/<file_id>', methods=['GET'])
def analyze(file_id: str):
    filepath = _get_filepath(file_id)
    if not filepath:
        return jsonify({'error': 'Dosya bulunamadı'}), 404

    try:
        result = run_full_analysis(filepath)
        return jsonify(result), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@analysis_bp.route('/charts/<file_id>', methods=['GET'])
def get_charts(file_id: str):
    filepath = _get_filepath(file_id)
    if not filepath:
        return jsonify({'error': 'Dosya bulunamadı'}), 404

    try:
        df = load_dataframe(filepath)
        charts = generate_all_charts(df)
        return jsonify(charts), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@analysis_bp.route('/chart/histogram/<file_id>', methods=['GET'])
def get_histogram(file_id: str):
    column = request.args.get('column')
    bins = int(request.args.get('bins', 30))
    if not column:
        return jsonify({'error': 'column parametresi gerekli'}), 400

    filepath = _get_filepath(file_id)
    if not filepath:
        return jsonify({'error': 'Dosya bulunamadı'}), 404

    try:
        df = load_dataframe(filepath)
        if column not in df.columns:
            return jsonify({'error': f'Sütun bulunamadı: {column}'}), 404
        chart = histogram(df, column, bins=bins)
        return jsonify({'chart': chart}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@analysis_bp.route('/chart/scatter/<file_id>', methods=['GET'])
def get_scatter(file_id: str):
    x_col = request.args.get('x')
    y_col = request.args.get('y')
    if not x_col or not y_col:
        return jsonify({'error': 'x ve y parametreleri gerekli'}), 400

    filepath = _get_filepath(file_id)
    if not filepath:
        return jsonify({'error': 'Dosya bulunamadı'}), 404

    try:
        df = load_dataframe(filepath)
        chart = scatter_plot(df, x_col, y_col)
        return jsonify({'chart': chart}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500
