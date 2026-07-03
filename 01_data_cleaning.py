

from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"

DATASET = DATA_DIR / "Dataset for Data Analytics.xlsx"
CLEANED_DATASET = DATA_DIR / "Cleaned_Dataset.xlsx"

# =====================================================
# LOAD DATASET
# =====================================================

print("=" * 60)
print("Loading Dataset...")
print("=" * 60)

try:
    df = pd.read_excel(DATASET)
    print("Dataset Loaded Successfully!\n")
except FileNotFoundError:
    print(f"Dataset not found:\n{DATASET}")
    raise SystemExit

# =====================================================
# DATASET OVERVIEW
# =====================================================

print("=" * 60)
print("DATASET OVERVIEW")
print("=" * 60)

print("\nShape of Dataset:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nData Types:")
print(df.dtypes)

print("\nFirst 5 Rows:")
print(df.head())


print("\n" + "=" * 60)
print("CHECKING MISSING VALUES")
print("=" * 60)

missing = df.isnull().sum()

print(missing)

if missing.sum() == 0:
    print("\nNo Missing Values Found.")
else:
    print("\nHandling Missing Values...")

    for col in df.columns:

        if df[col].dtype == "object":
            df[col] = df[col].fillna("Unknown")

        else:
            df[col] = df[col].fillna(df[col].median())

print("\nRemaining Missing Values:")
print(df.isnull().sum())


print("\n" + "=" * 60)
print("CHECKING DUPLICATES")
print("=" * 60)

duplicates = df.duplicated().sum()

print(f"Duplicate Rows : {duplicates}")

if duplicates > 0:
    df = df.drop_duplicates()
    print("Duplicate Rows Removed.")
else:
    print("No Duplicate Rows Found.")


print("\n" + "=" * 60)
print("CHECKING DATE COLUMNS")
print("=" * 60)

for col in df.columns:

    if "date" in col.lower():

        try:
            df[col] = pd.to_datetime(df[col])
            print(f"{col} converted successfully.")

        except Exception:
            print(f"Could not convert {col}")


print("\n" + "=" * 60)
print("STANDARDIZING TEXT")
print("=" * 60)

for col in df.select_dtypes(include="object"):

    df[col] = df[col].astype(str).str.strip()

print("Done.")

df.to_excel(CLEANED_DATASET, index=False)

print("\n" + "=" * 60)
print("DATA CLEANING COMPLETED")
print("=" * 60)

print(f"Cleaned Dataset Saved At:\n{CLEANED_DATASET}")