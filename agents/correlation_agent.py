def get_correlations(df):

    numeric_df = df.select_dtypes(include="number")

    if numeric_df.shape[1] < 2:
        return {}

    corr_matrix = numeric_df.corr()

    results = {}

    for col1 in corr_matrix.columns:

        for col2 in corr_matrix.columns:

            if col1 != col2:

                results[f"{col1} vs {col2}"] = round(
                    corr_matrix.loc[col1, col2],
                    2
                )

    return results