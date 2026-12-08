
import pandas as pd
import numpy as np


# LOAD CSV
def load_dataset(file):
    df = pd.read_csv(file)

    if df.empty:
        raise ValueError("The CSV file is empty.")

    if len(df.columns) == 0:
        raise ValueError("No columns found in the CSV.")

    return df


# INSPECT DATASET
def inspect_dataset(df):
    return {
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "column_names": df.columns.tolist(),
        "data_types": {
            str(col): str(dtype)
            for col, dtype in df.dtypes.items()
        },
        "missing_values": {
            str(col): int(value)
            for col, value in df.isna().sum().items()
        }
    }


# SELECT NUMERICAL COLUMNS
def select_numerical_columns(df):
    numerical_df = df.select_dtypes(include=["number"]).copy()

    if numerical_df.empty:
        raise ValueError(
            "No numerical columns found in the CSV."
        )

    return numerical_df


# CLEAN NUMERICAL DATA
def clean_numerical_data(df):
    df = df.replace([np.inf, -np.inf], np.nan)

    # Remove columns containing only missing values
    df = df.dropna(axis=1, how="all")

    if df.empty or df.shape[1] == 0:
        raise ValueError("No usable numerical data found.")

    # Replace missing values with the median
    for column in df.columns:
        median = df[column].median()
        df[column] = df[column].fillna(median)

    return df


# ANALYZE DATA
def analyze_data(df):
    statistics = {}

    for column in df.columns:
        series = df[column]

        statistics[str(column)] = {
            "mean": float(series.mean()),
            "median": float(series.median()),
            "std": float(series.std()) if len(series) > 1 else 0.0,
            "min": float(series.min()),
            "max": float(series.max())
        }

    return statistics


# NORMALIZE DATA
def normalize_data(df):
    normalized_df = pd.DataFrame(index=df.index)

    for column in df.columns:
        min_value = df[column].min()
        max_value = df[column].max()

        if max_value == min_value:
            normalized_df[column] = 0.5
        else:
            normalized_df[column] = (
                    (df[column] - min_value) /
                    (max_value - min_value)
            )

    return normalized_df


# MAP NUMERICAL VALUES TO ARTISTIC PARAMETERS
def create_artistic_parameters(normalized_df):
    artistic_data = {}

    for column in normalized_df.columns:
        values = normalized_df[column]

        artistic_data[str(column)] = {
            "angle": (values * 2 * np.pi).tolist(),
            "hue": (values * 300).tolist(),
            "length": (20 + values * 180).tolist(),
            "density": (10 + values * 90).tolist(),
            "rotation": (values * 360).tolist()
        }

    return artistic_data


# COMPLETE DATA PROCESSING PIPELINE
def process_dataset(file):

    df = load_dataset(file)

    metadata = inspect_dataset(df)

    numerical_df = select_numerical_columns(df)

    clean_df = clean_numerical_data(numerical_df)

    statistics = analyze_data(clean_df)

    normalized_df = normalize_data(clean_df)

    artistic_data = create_artistic_parameters(normalized_df)

    # resultat final
    result = {
        "metadata": metadata,
        "statistics": statistics,
        "artistic_data": artistic_data
    }

    return result
