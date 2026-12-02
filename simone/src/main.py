import os
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots


from my_ts_library import (
    plot_daily_pattern_with_boxplot,
    plot_weekly_pattern_with_boxplot,
    plot_monthly_pattern_with_boxplot,
    plot_histogram_boxplot,
    series_decomposition,
    rolling_mean_variance,
    series_FFT,
    stationary_analysis_ACF_PACF,
    stationary_statistical_test_analysis,
)

from data_preprocessing import missing_values_analysis

# ==============================================================================

DATA_DIR = Path("simone/data/")


figures_folder_path = "simone/figures/"


# delete old plots:
for file in os.listdir(figures_folder_path):
    if file.endswith((".png", ".jpg", ".jpeg", ".html")):
        os.remove(os.path.join(figures_folder_path, file))


file_loading_setting = 1  # 0=load just one file   ;   1=load and concatenate all files

if file_loading_setting == 0:  # 0=load just one file
    files = sorted(
        DATA_DIR.glob("110_SystemGeneration_30.Dec.2025.00.00_28.Jan.2026.23.59.csv")
    )
elif file_loading_setting == 1:  # 1=load and concatenate all files
    files = sorted(DATA_DIR.glob("*.csv"))  # 1=load and concatenate all files
else:
    raise ValueError(f"Invalid file_loading_setting: {file_loading_setting}")

# create and fill list of dataframes:
dfs = []
for file in files:
    df = pd.read_csv(file)
    df.columns = (
        df.columns.str.strip()
    )  # Remove leading/trailing whitespace from column names
    dfs.append(df)

data = pd.concat(dfs, ignore_index=True)

data = data.rename(
    columns={
        #  "original_column_name": "new_column_name"
        "DATE & TIME": "datetime",
        "ACTUAL GENERATION(MW)": "actual_generation_mw",
        "REGION": "region",
    }
)


print("\n\nINFORMATION ABOUT THE DATASET:")
print(f"   - Column names: {list(data.columns)}")
print(f"   - Type of data: {type(data)}")
print(f"   - Data shape: {data.shape}")
print(f"   - Data types:\n{data.dtypes}")

print(f"\n\nDATASET FIRST FEW ROWS:\n{data.head()}")


print(f"\nIrish regions present in the dataset:\n   {data['region'].unique()}")


expected_region = "All Island"  # "All Island" ; Republic of Ireland ; Northern Ireland

unique_regions = data["region"].unique()

# check if the dataset contains only the expected region:
if len(unique_regions) != 1 or unique_regions[0] != expected_region:
    raise ValueError(
        f"Expected only region '{expected_region}', " f"but found: {unique_regions}"
    )

# after confirming that the dataset contains only the expected region, the "region" column ca be dropped as it is no longer needed:
data = data.drop(columns=["region"])


data["datetime"] = pd.to_datetime(
    data["datetime"], format="%d %B %Y %H:%M"
)  # convert into datetime format
data = data.set_index("datetime")

print(f"\n\nFIRST FEW ROWS of UPDATED DATASET:\n{data.head()}")


# Checks if dataset contains duplicate timestamps in its index:
duplicates = data.index.duplicated()
print("\n\nNumber of duplicate timestamps:", duplicates.sum())

data = data.sort_index()


print("Column names:", data.columns.tolist())

# The pandas dataframe is convertet into a pandas series:
data_series = data["actual_generation_mw"]


# ===========================================================================
# MISSING VALUES ANALYSIS:
missing_values_analysis(
    data_series,
    figures_folder_path,
    output_file_name="NaN_plots_before_imputation.html",
)


# ===========================================================================
# DATA IMPUTATION:
data_imputed_df = data.interpolate(method="linear")


# The pandas dataframe is convertet into a pandas series:
data_imputed_series = data_imputed_df["actual_generation_mw"]


# ===========================================================================
# MISSING VALUES ANALYSIS:
missing_values_analysis(
    data_imputed_series,
    figures_folder_path,
    output_file_name="NaN_plots_after_imputation.html",
)


# ===========================================================================
# DATA PLOTTING:

plot_daily_pattern_with_boxplot(
    df_input=data_imputed_df,
    column_name="actual_generation_mw",
    output_folder_path=figures_folder_path,
)


plot_weekly_pattern_with_boxplot(
    df_input=data_imputed_df,
    column_name="actual_generation_mw",
    output_folder_path=figures_folder_path,
)


plot_monthly_pattern_with_boxplot(
    df_name=data_imputed_df,
    column_name="actual_generation_mw",
    output_folder_path=figures_folder_path,
)


plot_histogram_boxplot(
    ts=data_imputed_df["actual_generation_mw"],
    ts_name="actual_generation_mw",
    n_bins=50,
    output_folder_path=figures_folder_path,
)


series_decomposition(
    ts=data_imputed_df["actual_generation_mw"],
    ts_name="actual_generation_mw",
    method="STL",
    model="additive",
    period=24 * 4,
    output_folder_path=figures_folder_path,
)


rolling_mean_variance(
    ts=data_imputed_df["actual_generation_mw"],
    window=20,
    ts_name="actual_generation_mw",
    output_folder_path=figures_folder_path,
)


series_FFT(
    ts=data_imputed_df["actual_generation_mw"],
    ts_name="actual_generation_mw",
    dt_in_days=15 / (24 * 60),  # 15 minutes in days
    max_period=50,
    output_folder_path=figures_folder_path,
)


# =======================================================================
# STATIONARIETY ANALYSIS:

stationary_analysis_ACF_PACF(
    ts=data_imputed_df["actual_generation_mw"],
    ts_name="actual_generation_mw",
    number_lags=200,
    output_folder_path=figures_folder_path,
)


stationary_statistical_test_analysis(
    ts=data_imputed_df["actual_generation_mw"], significance_level=0.05
)
