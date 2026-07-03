

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
GRAPH_DIR = BASE_DIR / "graphs"

DATASET = DATA_DIR / "Cleaned_Dataset.xlsx"

GRAPH_DIR.mkdir(exist_ok=True)

print("=" * 60)
print("Loading Dataset...")
print("=" * 60)

df = pd.read_excel(DATASET)

sns.set_style("whitegrid")

numeric_cols = df.select_dtypes(include="number").columns
cat_cols = df.select_dtypes(include="object").columns

print("Creating Histograms...")

for col in numeric_cols:

    plt.figure(figsize=(8,5))

    plt.hist(df[col], bins=20)

    plt.title(f"Distribution of {col}")

    plt.xlabel(col)

    plt.ylabel("Frequency")

    plt.tight_layout()

    plt.savefig(GRAPH_DIR / f"{col}_histogram.png")

    plt.close()

print("Creating Boxplots...")

for col in numeric_cols:

    plt.figure(figsize=(8,5))

    sns.boxplot(x=df[col])

    plt.title(f"Boxplot of {col}")

    plt.tight_layout()

    plt.savefig(GRAPH_DIR / f"{col}_boxplot.png")

    plt.close()

print("Creating Bar Charts...")

for col in cat_cols:

    plt.figure(figsize=(10,5))

    df[col].value_counts().head(10).plot(kind="bar")

    plt.title(f"Top 10 {col}")

    plt.ylabel("Count")

    plt.tight_layout()

    plt.savefig(GRAPH_DIR / f"{col}_bar.png")

    plt.close()


if len(cat_cols) > 0:

    plt.figure(figsize=(7,7))

    df[cat_cols[0]].value_counts().head(5).plot(
        kind="pie",
        autopct="%1.1f%%"
    )

    plt.ylabel("")

    plt.title(f"{cat_cols[0]} Distribution")

    plt.tight_layout()

    plt.savefig(GRAPH_DIR / "pie_chart.png")

    plt.close()

print("Creating Heatmap...")

plt.figure(figsize=(10,6))

sns.heatmap(
    df[numeric_cols].corr(),
    annot=True,
    cmap="coolwarm"
)

plt.title("Correlation Heatmap")

plt.tight_layout()

plt.savefig(GRAPH_DIR / "correlation_heatmap.png")

plt.close()

if len(numeric_cols) >= 2:

    plt.figure(figsize=(8,6))

    plt.scatter(df[numeric_cols[0]], df[numeric_cols[1]])

    plt.xlabel(numeric_cols[0])

    plt.ylabel(numeric_cols[1])

    plt.title(f"{numeric_cols[0]} vs {numeric_cols[1]}")

    plt.tight_layout()

    plt.savefig(GRAPH_DIR / "scatter_plot.png")

    plt.close()



if len(numeric_cols) > 0:

    plt.figure(figsize=(10,5))

    plt.plot(df[numeric_cols[0]])

    plt.title(f"{numeric_cols[0]} Trend")

    plt.xlabel("Index")

    plt.ylabel(numeric_cols[0])

    plt.tight_layout()

    plt.savefig(GRAPH_DIR / "line_chart.png")

    plt.close()

print("\n" + "=" * 60)
print("PROJECT 4 COMPLETED SUCCESSFULLY")
print("=" * 60)

print(f"Graphs saved in:\n{GRAPH_DIR}")