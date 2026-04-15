import pandas as pd
import numpy as np
from scipy import stats


def load_dataframe(filepath: str) -> pd.DataFrame:
    """CSV, Excel veya JSON dosyasını DataFrame'e yükler."""
    ext = filepath.rsplit('.', 1)[-1].lower()
    if ext == 'csv':
        return pd.read_csv(filepath)
    elif ext in ('xlsx', 'xls'):
        return pd.read_excel(filepath)
    elif ext == 'json':
        return pd.read_json(filepath)
    raise ValueError(f"Desteklenmeyen dosya formatı: {ext}")


def get_summary(df: pd.DataFrame) -> dict:
    """Veri seti hakkında genel özet bilgileri döndürür."""
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    categorical_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()

    return {
        "row_count": len(df),
        "column_count": len(df.columns),
        "columns": df.columns.tolist(),
        "numeric_columns": numeric_cols,
        "categorical_columns": categorical_cols,
        "missing_values": df.isnull().sum().to_dict(),
        "missing_percentage": (df.isnull().sum() / len(df) * 100).round(2).to_dict(),
        "dtypes": {col: str(dtype) for col, dtype in df.dtypes.items()},
        "preview": df.head(10).replace({np.nan: None}).to_dict(orient='records'),
    }


def get_descriptive_stats(df: pd.DataFrame) -> dict:
    """Sayısal sütunlar için tanımlayıcı istatistikler."""
    numeric_df = df.select_dtypes(include=[np.number])
    if numeric_df.empty:
        return {}

    desc = numeric_df.describe().round(4)
    result = {}

    for col in numeric_df.columns:
        series = numeric_df[col].dropna()
        skewness = float(series.skew()) if len(series) > 2 else None
        kurtosis = float(series.kurtosis()) if len(series) > 3 else None

        result[col] = {
            "count": int(desc.loc['count', col]),
            "mean": float(desc.loc['mean', col]),
            "std": float(desc.loc['std', col]),
            "min": float(desc.loc['min', col]),
            "q25": float(desc.loc['25%', col]),
            "median": float(desc.loc['50%', col]),
            "q75": float(desc.loc['75%', col]),
            "max": float(desc.loc['max', col]),
            "variance": float(series.var()),
            "skewness": round(skewness, 4) if skewness is not None else None,
            "kurtosis": round(kurtosis, 4) if kurtosis is not None else None,
        }

    return result


def get_correlation(df: pd.DataFrame, method: str = 'pearson') -> dict:
    """Sayısal sütunlar arasındaki korelasyon matrisini döndürür."""
    numeric_df = df.select_dtypes(include=[np.number])
    if numeric_df.shape[1] < 2:
        return {"matrix": {}, "columns": []}

    corr = numeric_df.corr(method=method).round(4)
    corr_clean = corr.replace({np.nan: None})

    return {
        "matrix": corr_clean.to_dict(),
        "columns": corr.columns.tolist(),
    }


def detect_outliers(df: pd.DataFrame) -> dict:
    """IQR ve Z-score yöntemleriyle outlier tespiti yapar."""
    numeric_df = df.select_dtypes(include=[np.number])
    result = {}

    for col in numeric_df.columns:
        series = numeric_df[col].dropna()
        if len(series) < 4:
            continue

        # IQR yöntemi
        q1 = series.quantile(0.25)
        q3 = series.quantile(0.75)
        iqr = q3 - q1
        lower_bound = q1 - 1.5 * iqr
        upper_bound = q3 + 1.5 * iqr
        iqr_outliers = series[(series < lower_bound) | (series > upper_bound)]

        # Z-score yöntemi
        z_scores = np.abs(stats.zscore(series))
        zscore_outliers = series[z_scores > 3]

        result[col] = {
            "iqr": {
                "lower_bound": round(float(lower_bound), 4),
                "upper_bound": round(float(upper_bound), 4),
                "count": int(len(iqr_outliers)),
                "percentage": round(len(iqr_outliers) / len(series) * 100, 2),
                "values": iqr_outliers.tolist()[:20],  # max 20 örnek
            },
            "zscore": {
                "threshold": 3,
                "count": int(len(zscore_outliers)),
                "percentage": round(len(zscore_outliers) / len(series) * 100, 2),
                "values": zscore_outliers.tolist()[:20],
            },
        }

    return result


def get_categorical_stats(df: pd.DataFrame) -> dict:
    """Kategorik sütunlar için frekans analizi."""
    cat_df = df.select_dtypes(include=['object', 'category'])
    result = {}

    for col in cat_df.columns:
        series = cat_df[col].dropna()
        value_counts = series.value_counts()
        result[col] = {
            "unique_count": int(series.nunique()),
            "top_values": value_counts.head(10).to_dict(),
            "frequencies": (value_counts.head(10) / len(series) * 100).round(2).to_dict(),
        }

    return result


def run_full_analysis(filepath: str) -> dict:
    """Tüm analizleri çalıştırır ve birleştirilmiş sonuç döndürür."""
    df = load_dataframe(filepath)

    return {
        "summary": get_summary(df),
        "descriptive_stats": get_descriptive_stats(df),
        "correlation": get_correlation(df),
        "outliers": detect_outliers(df),
        "categorical_stats": get_categorical_stats(df),
    }
