import seaborn as sns
import matplotlib.pyplot as plt
import os

os.makedirs("graphs", exist_ok=True)


def generate_graphs(df, column):

    paths = []

    # Histogram
    plt.figure(figsize=(8,5))
    sns.histplot(df[column], kde=True)

    plt.title(f"{column} Distribution")

    hist_path = f"graphs/{column}_hist.png"

    plt.savefig(hist_path)
    plt.close()

    paths.append(hist_path)

    # Boxplot
    plt.figure(figsize=(8,5))
    sns.boxplot(y=df[column])

    plt.title(f"{column} Boxplot")

    box_path = f"graphs/{column}_box.png"

    plt.savefig(box_path)
    plt.close()

    paths.append(box_path)

    return paths


def generate_correlation_heatmap(df):

    numeric_df = df.select_dtypes(include="number")

    if numeric_df.shape[1] < 2:
        return None

    corr = numeric_df.corr()

    plt.figure(figsize=(10,8))

    sns.heatmap(
        corr,
        annot=True,
        cmap="coolwarm",
        fmt=".2f"
    )

    plt.title("Correlation Heatmap")

    heatmap_path = "graphs/correlation_heatmap.png"

    plt.savefig(heatmap_path)
    plt.close()

    return heatmap_path