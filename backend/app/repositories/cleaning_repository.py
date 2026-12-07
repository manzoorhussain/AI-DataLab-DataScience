import pandas as pd

from app.repositories.dataset_repository import load_dataset


def get_dataset_for_cleaning():
    return load_dataset()


def save_cleaned_dataset(df):
    output_path = "datasets/StudentPerformanceFactors_Cleaned.csv"

    df.to_csv(output_path, index=False)

    return output_path