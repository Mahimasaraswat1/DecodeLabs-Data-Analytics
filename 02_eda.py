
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
print("Loading Cleaned Dataset...")
print("=" * 60)

df = pd.read_excel(DATASET)

print("\nDataset Shape:")
print(df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nData Types:")
print(df.dtypes)


print("\n" + "=" * 60)
print("DESCRIPTIVE STATISTICS")
print("=" * 60)

print(df.describe(include="all"))

print("\n" + "=" * 60)
print("MISSING VALUES")
print("=" * 60)

print(df.isnull().sum())

print("\n" + "=" * 60)
print("DUPLICATE ROWS")
print("=" * 60)

print(df.duplicated().sum())


numeric_cols = df.select_dtypes(include="number").columns

print("\nNumeric Columns:")

for col in numeric_cols:

    print(f"\n----- {col} -----")

    print("Mean   :", df[col].mean())
    print("Median :", df[col].median())
    print("Min    :", df[col].min())
    print("Max    :", df[col].max())
    print("Std Dev:", df[col].std())

print("\nCreating Histograms...")

for col in numeric_cols:

    plt.figure(figsize=(8,5))

    plt.hist(df[col], bins=20)

    plt.title(f"{col} Distribution")

    plt.xlabel(col)

    plt.ylabel("Frequency")

    plt.tight_layout()

    plt.savefig(GRAPH_DIR / f"{col}_histogram.png")

    plt.close()



print("Creating Boxplots...")

for col in numeric_cols:

    plt.figure(figsize=(8,5))

    sns.boxplot(x=df[col])

    plt.title(f"{col} Boxplot")

    plt.tight_layout()

    plt.savefig(GRAPH_DIR / f"{col}_boxplot.png")

    plt.close()

print("Creating Bar Charts...")

cat_cols = df.select_dtypes(include="object").columns

for col in cat_cols:

    plt.figure(figsize=(10,5))

    df[col].value_counts().head(10).plot(kind="bar")

    plt.title(col)

    plt.ylabel("Count")

    plt.tight_layout()

    plt.savefig(GRAPH_DIR / f"{col}_bar.png")

    plt.close()


print("Creating Correlation Heatmap...")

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

print("\n" + "=" * 60)
print("OUTLIER ANALYSIS")
print("=" * 60)

for col in numeric_cols:

    Q1 = df[col].quantile(0.25)

    Q3 = df[col].quantile(0.75)

    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR

    upper = Q3 + 1.5 * IQR

    outliers = df[(df[col] < lower) | (df[col] > upper)]

    print(f"{col}: {len(outliers)} outliers")

print("\n" + "=" * 60)
print("EDA COMPLETED SUCCESSFULLY")
print("=" * 60)

print(f"Graphs saved in:\n{GRAPH_DIR}")