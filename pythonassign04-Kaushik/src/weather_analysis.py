# WEATHER DATA VISUALIZATION - FINAL ROBUST CODE

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# -------------------------------------------
# STEP 1: Resolve paths safely
# -------------------------------------------

# Folder where this script lives: ...\pythonassign04-Kaushik\src
THIS_DIR = os.path.dirname(os.path.abspath(__file__))

# Project root folder: ...\pythonassign04-Kaushik
ROOT_DIR = os.path.dirname(THIS_DIR)

DATA_DIR = os.path.join(ROOT_DIR, "data")
PLOTS_DIR = os.path.join(ROOT_DIR, "plots")

os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(PLOTS_DIR, exist_ok=True)

# Try both possible names: raw_weather.csv or weather.csv
csv_path = None
for name in ["raw_weather.csv", "weather.csv"]:
    candidate = os.path.join(DATA_DIR, name)
    if os.path.exists(candidate):
        csv_path = candidate
        break

if csv_path is None:
    raise FileNotFoundError(
        f"No CSV found in {DATA_DIR}. Put raw_weather.csv or weather.csv there."
    )

print("Using dataset file:", csv_path)

# -------------------------------------------
# STEP 2: Load CSV file
# -------------------------------------------

df = pd.read_csv(csv_path)
print("First 5 rows from dataset:")
print(df.head())

# -------------------------------------------
# STEP 3 - DATA CLEANING
# -------------------------------------------

numeric_cols = [
    "MinTemp", "MaxTemp", "Rainfall", "Evaporation", "Sunshine",
    "WindGustSpeed", "WindSpeed9am", "WindSpeed3pm",
    "Humidity9am", "Humidity3pm", "Pressure9am", "Pressure3pm",
    "Cloud9am", "Cloud3pm", "Temp9am", "Temp3pm"
]

# Keep only numeric columns that actually exist
numeric_cols = [c for c in numeric_cols if c in df.columns]

# Convert to numeric where possible
for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Fill missing numeric values with column means
df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].mean())

print("\nMissing values after cleaning:")
print(df[numeric_cols].isnull().sum())

# -------------------------------------------
# STEP 4 - STATISTICAL ANALYSIS
# -------------------------------------------

print("\nOverall Dataset Statistics:")
print(df[numeric_cols].describe())

# Temp range grouping based on MaxTemp
if "MaxTemp" in df.columns:
    df["TempRange"] = pd.cut(
        df["MaxTemp"],
        bins=[-50, 10, 20, 30, 60],
        labels=["Very Cold", "Cold", "Warm", "Hot"]
    )
    range_stats = df.groupby("TempRange")[numeric_cols].mean()
    print("\nTemperature Range Stats (Mean):")
    print(range_stats)
else:
    print("\nNo 'MaxTemp' column found – skipping TempRange grouping.")

# -------------------------------------------
# STEP 5 - VISUALIZATION (GRAPHS)
# -------------------------------------------

# 1️⃣ Line Plot - Max Temperature Trend
if "MaxTemp" in df.columns:
    plt.figure(figsize=(10, 4))
    plt.plot(df["MaxTemp"])
    plt.title("Daily Max Temperature Trend")
    plt.xlabel("Index")
    plt.ylabel("Max Temperature (°C)")
    plt.tight_layout()
    plt.savefig(os.path.join(PLOTS_DIR, "max_temperature_trend.png"))
    plt.close()

# 2️⃣ Bar Chart - Rainfall (first 30 days)
if "Rainfall" in df.columns:
    plt.figure(figsize=(10, 4))
    plt.bar(df.index[:30], df["Rainfall"][:30])
    plt.title("Rainfall Distribution - First 30 Days")
    plt.xlabel("Days")
    plt.ylabel("Rainfall (mm)")
    plt.tight_layout()
    plt.savefig(os.path.join(PLOTS_DIR, "rainfall_distribution.png"))
    plt.close()

# 3️⃣ Scatter Plot - Temp vs Humidity (3 PM)
if "Temp3pm" in df.columns and "Humidity3pm" in df.columns:
    plt.figure(figsize=(6, 4))
    plt.scatter(df["Temp3pm"], df["Humidity3pm"])
    plt.title("Humidity vs Temperature (3 PM)")
    plt.xlabel("Temp at 3PM (°C)")
    plt.ylabel("Humidity at 3PM (%)")
    plt.tight_layout()
    plt.savefig(os.path.join(PLOTS_DIR, "humidity_vs_temp.png"))
    plt.close()

# 4️⃣ Combined Plot - MaxTemp & Rainfall
if "MaxTemp" in df.columns and "Rainfall" in df.columns:
    plt.figure(figsize=(10, 5))
    plt.subplot(2, 1, 1)
    plt.plot(df["MaxTemp"])
    plt.title("Max Temperature Trend")
    plt.subplot(2, 1, 2)
    plt.plot(df["Rainfall"])
    plt.title("Rainfall Trend")
    plt.tight_layout()
    plt.savefig(os.path.join(PLOTS_DIR, "temp_rainfall_combined.png"))
    plt.close()

print("\nAll graphs (that could be created) saved in 'plots' folder!")

# -------------------------------------------
# STEP 6 - EXPORT CLEANED DATA
# -------------------------------------------

cleaned_path = os.path.join(DATA_DIR, "cleaned_weather.csv")
df.to_csv(cleaned_path, index=False)
print("\nCleaned data exported to:", cleaned_path)
print("\n✨ Analysis Completed Successfully! ✨")
