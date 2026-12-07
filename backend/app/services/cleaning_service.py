
import pandas as pd

from app.repositories.cleaning_repository import (get_dataset_for_cleaning,save_cleaned_dataset)


def get_missing_values_report():

    df = get_dataset_for_cleaning()

    missing_data = df.isnull().sum()

    result = []

    for column, count in missing_data.items():

        if count > 0:
            result.append({
                "column": column,
                "missing_values": int(count),
                "missing_percentage": round(
                    (count / len(df)) * 100, 2
                )
            })

    return {
        "total_missing_values": int(missing_data.sum()),
        "columns_with_missing_values": result
    }


def clean_missing_values(strategy):

    df = get_dataset_for_cleaning()

    if strategy not in ["mean", "median", "mode", "drop_rows"]:
        raise ValueError("Invalid cleaning strategy")

    if strategy == "drop_rows":

        df = df.dropna()

    elif strategy == "mode":

        for column in df.columns:

            if df[column].isnull().any():

                mode_values = df[column].mode()

                if not mode_values.empty:
                    df[column] = df[column].fillna(mode_values.iloc[0])

    else:

        numerical_columns = df.select_dtypes(
            include="number"
        ).columns

        categorical_columns = df.select_dtypes(
            include=["object", "category", "bool"]
        ).columns

        for column in numerical_columns:

            if strategy == "mean":
                fill_value = df[column].mean()
            else:
                fill_value = df[column].median()

            if pd.notna(fill_value):
                df[column] = df[column].fillna(fill_value)

        for column in categorical_columns:

            mode_values = df[column].mode()

            if not mode_values.empty:
                df[column] = df[column].fillna(mode_values.iloc[0])

    output_path = save_cleaned_dataset(df)

    return {
        "message": "Missing values cleaning completed",
        "strategy": strategy,
        "remaining_missing_values": int(df.isnull().sum().sum()),
        "total_records_after_cleaning": len(df),
        "cleaned_file": output_path
    }
