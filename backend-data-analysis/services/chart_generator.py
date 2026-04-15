import io
import base64
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')  # GUI olmadan render
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import seaborn as sns

# Genel grafik teması
sns.set_theme(style="whitegrid", palette="muted")
CHART_DPI = 120
CHART_SIZE = (10, 6)


def _fig_to_base64(fig) -> str:
    """Matplotlib figure'ü base64 PNG string'e çevirir."""
    buf = io.BytesIO()
    fig.savefig(buf, format='png', dpi=CHART_DPI, bbox_inches='tight')
    buf.seek(0)
    encoded = base64.b64encode(buf.read()).decode('utf-8')
    plt.close(fig)
    return f"data:image/png;base64,{encoded}"


def histogram(df: pd.DataFrame, column: str, bins: int = 30) -> str:
    """Histogram + KDE grafiği üretir."""
    series = df[column].dropna()
    fig, ax = plt.subplots(figsize=CHART_SIZE)
    ax.hist(series, bins=bins, color='steelblue', edgecolor='white', alpha=0.8, density=True)

    # KDE eğrisi
    from scipy.stats import gaussian_kde
    if len(series) > 1:
        kde = gaussian_kde(series)
        x = np.linspace(series.min(), series.max(), 300)
        ax.plot(x, kde(x), color='crimson', linewidth=2, label='KDE')

    ax.axvline(series.mean(), color='orange', linestyle='--', linewidth=1.5, label=f'Ort: {series.mean():.2f}')
    ax.axvline(series.median(), color='green', linestyle='--', linewidth=1.5, label=f'Medyan: {series.median():.2f}')
    ax.set_title(f'{column} — Dağılım', fontsize=14, fontweight='bold')
    ax.set_xlabel(column)
    ax.set_ylabel('Yoğunluk')
    ax.legend()
    return _fig_to_base64(fig)


def boxplot(df: pd.DataFrame, columns: list) -> str:
    """Seçilen sayısal sütunlar için box plot üretir."""
    data = [df[col].dropna().values for col in columns]
    fig, ax = plt.subplots(figsize=CHART_SIZE)
    bp = ax.boxplot(data, labels=columns, patch_artist=True, notch=False)

    colors = sns.color_palette("muted", len(columns))
    for patch, color in zip(bp['boxes'], colors):
        patch.set_facecolor(color)
        patch.set_alpha(0.7)

    ax.set_title('Kutu Grafiği (Box Plot)', fontsize=14, fontweight='bold')
    ax.set_ylabel('Değer')
    ax.tick_params(axis='x', rotation=30)
    return _fig_to_base64(fig)


def correlation_heatmap(df: pd.DataFrame) -> str:
    """Korelasyon ısı haritası üretir."""
    numeric_df = df.select_dtypes(include=[np.number])
    if numeric_df.shape[1] < 2:
        return None

    corr = numeric_df.corr()
    size = max(8, min(16, numeric_df.shape[1] * 1.2))
    fig, ax = plt.subplots(figsize=(size, size * 0.8))

    mask = np.triu(np.ones_like(corr, dtype=bool))
    sns.heatmap(
        corr, mask=mask, annot=True, fmt='.2f', cmap='RdYlGn',
        center=0, vmin=-1, vmax=1, square=True, linewidths=0.5,
        cbar_kws={"shrink": 0.8}, ax=ax
    )
    ax.set_title('Korelasyon Isı Haritası', fontsize=14, fontweight='bold')
    return _fig_to_base64(fig)


def scatter_plot(df: pd.DataFrame, x_col: str, y_col: str) -> str:
    """İki sütun arasında scatter plot + regresyon doğrusu üretir."""
    clean = df[[x_col, y_col]].dropna()
    fig, ax = plt.subplots(figsize=CHART_SIZE)
    ax.scatter(clean[x_col], clean[y_col], alpha=0.5, color='steelblue', s=25, label='Veri')

    # Regresyon doğrusu
    if len(clean) > 1:
        m, b = np.polyfit(clean[x_col], clean[y_col], 1)
        x_line = np.linspace(clean[x_col].min(), clean[x_col].max(), 200)
        ax.plot(x_line, m * x_line + b, color='crimson', linewidth=2, label=f'y = {m:.2f}x + {b:.2f}')

    ax.set_title(f'{x_col} vs {y_col}', fontsize=14, fontweight='bold')
    ax.set_xlabel(x_col)
    ax.set_ylabel(y_col)
    ax.legend()
    return _fig_to_base64(fig)


def bar_chart(df: pd.DataFrame, column: str, top_n: int = 15) -> str:
    """Kategorik sütun için bar chart üretir."""
    counts = df[column].value_counts().head(top_n)
    fig, ax = plt.subplots(figsize=CHART_SIZE)
    colors = sns.color_palette("muted", len(counts))
    bars = ax.barh(counts.index.astype(str), counts.values, color=colors, edgecolor='white')

    for bar, val in zip(bars, counts.values):
        ax.text(bar.get_width() + 0.1, bar.get_y() + bar.get_height() / 2,
                str(val), va='center', fontsize=9)

    ax.set_title(f'{column} — Frekans Dağılımı (Top {top_n})', fontsize=14, fontweight='bold')
    ax.set_xlabel('Adet')
    ax.invert_yaxis()
    return _fig_to_base64(fig)


def missing_values_chart(df: pd.DataFrame) -> str:
    """Eksik değerlerin sütunlara göre bar grafiği."""
    missing = df.isnull().sum()
    missing = missing[missing > 0].sort_values(ascending=True)
    if missing.empty:
        return None

    fig, ax = plt.subplots(figsize=(CHART_SIZE[0], max(4, len(missing) * 0.5)))
    pct = (missing / len(df) * 100).round(1)
    colors = ['#e74c3c' if p > 20 else '#f39c12' if p > 5 else '#3498db' for p in pct]
    bars = ax.barh(missing.index, missing.values, color=colors)

    for bar, p in zip(bars, pct.values):
        ax.text(bar.get_width() + 0.1, bar.get_y() + bar.get_height() / 2,
                f'{p}%', va='center', fontsize=9)

    ax.set_title('Eksik Değer Analizi', fontsize=14, fontweight='bold')
    ax.set_xlabel('Eksik Değer Sayısı')
    return _fig_to_base64(fig)


def generate_all_charts(df: pd.DataFrame) -> dict:
    """Veri setine göre tüm uygun grafikleri üretir."""
    charts = {}
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    cat_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()

    # Eksik değer grafiği
    mv_chart = missing_values_chart(df)
    if mv_chart:
        charts['missing_values'] = mv_chart

    # Korelasyon ısı haritası
    if len(numeric_cols) >= 2:
        charts['correlation_heatmap'] = correlation_heatmap(df)

    # Histogramlar (ilk 6 sayısal sütun)
    charts['histograms'] = {}
    for col in numeric_cols[:6]:
        charts['histograms'][col] = histogram(df, col)

    # Boxplot (tüm sayısal sütunlar, max 10)
    if numeric_cols:
        charts['boxplot'] = boxplot(df, numeric_cols[:10])

    # Bar charts (ilk 4 kategorik sütun)
    charts['bar_charts'] = {}
    for col in cat_cols[:4]:
        charts['bar_charts'][col] = bar_chart(df, col)

    # Scatter plot (ilk 2 sayısal sütun)
    if len(numeric_cols) >= 2:
        charts['scatter'] = scatter_plot(df, numeric_cols[0], numeric_cols[1])

    return charts
