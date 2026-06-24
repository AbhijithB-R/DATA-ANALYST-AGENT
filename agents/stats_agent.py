def analyze_column(series):

    q1 = series.quantile(0.25)
    q3 = series.quantile(0.75)

    iqr = q3-q1

    lower = q1 - 1.5*iqr
    upper = q3 + 1.5*iqr

    outliers = series[
        (series<lower) |
        (series>upper)
    ]

    return {
        "mean": round(series.mean(),2),
        "median": round(series.median(),2),
        "std": round(series.std(),2),
        "min": round(series.min(),2),
        "max": round(series.max(),2),
        "q1": round(q1,2),
        "q3": round(q3,2),
        "skewness": round(series.skew(),2),
        "outlier_count": len(outliers)
    }