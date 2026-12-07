from app.repositories.dataset_repository import load_dataset
import pandas as pd


#This is dataset summary 
def load_dataset_summary():
    df=load_dataset()
    return {
        "total_rows": len(df),
        "total_columns": len(df.columns),
        "columns": df.columns.tolist(),
        "preview": df.head(5).to_dict(orient="records")
    }

# load dataset statistices
def get_dataset_statistics():
    df = load_dataset()

    return {
        "total_students": int(len(df)),
        "total_columns": int(len(df.columns)),
        "average_exam_score": round(float(df["Exam_Score"].mean()), 2),
        "highest_exam_score": int(df["Exam_Score"].max()),
        "lowest_exam_score": int(df["Exam_Score"].min()),
        "missing_values": int(df.isnull().sum().sum()),
        "duplicate_records": int(df.duplicated().sum())
    }

# Aapply analysis in miss values
def get_missing_values_analysis():

    df = load_dataset()

    missing_data = df.isnull().sum()

    result = []

    for column, count in missing_data.items():

        result.append({
            "column": column,
            "missing_values": int(count),
            "missing_percentage": round(
                (count / len(df)) * 100, 2
            )
        })

    return result
    

def get_missing_values_analysis():

    df = load_dataset()

    missing_data = df.isnull().sum()

    result = []

    for column, count in missing_data.items():

       
            result.append({
                "column": column,
                "missing_values": int(count),
                "missing_percentage": round(
                    (count / len(df)) * 100, 2
                )
            })

    return result





def get_missing_values_analysis_non_zero():

    df = load_dataset()

    missing_data = df.isnull().sum()

    total_missing_values = int(missing_data.sum())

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
        "total_missing_values": total_missing_values,
        "columns_with_missing_values": result
    }


# Duplicate Record
def get_duplicate_records_analysis():

    df = load_dataset()

    total_rows = len(df)

    duplicate_records = int(df.duplicated().sum())

    unique_records = total_rows - duplicate_records

    duplicate_percentage = round(
        (duplicate_records / total_rows) * 100, 2
    ) if total_rows > 0 else 0

    return {
        "total_records": total_rows,
        "duplicate_records": duplicate_records,
        "unique_records": unique_records,
        "duplicate_percentage": duplicate_percentage
    }


def get_data_quality_overview():

    df = load_dataset()

    total_records = len(df)
    total_columns = len(df.columns)

    total_cells = total_records * total_columns

    total_missing_values = int(df.isnull().sum().sum())

    duplicate_records = int(df.duplicated().sum())

    complete_records = int(
        ((df.isnull().sum(axis=1) == 0) & (~df.duplicated())).sum()
    )

    complete_records_percentage = round(
        (complete_records / total_records) * 100, 2
    ) if total_records > 0 else 0

    return {
        "total_records": total_records,
        "total_columns": total_columns,
        "total_cells": total_cells,
        "total_missing_values": total_missing_values,
        "duplicate_records": duplicate_records,
        "complete_records": complete_records,
        "complete_records_percentage": complete_records_percentage
    }



def get_numerical_columns_analysis():

    df = load_dataset()

    numerical_df = df.select_dtypes(include="number")

    result = {}

    for column in numerical_df.columns:

        data = numerical_df[column].dropna()

        result[column] = {
            "count": int(data.count()),
            "mean": round(float(data.mean()), 2) if len(data) > 0 else None,
            "median": round(float(data.median()), 2) if len(data) > 0 else None,
            "minimum": float(data.min()) if len(data) > 0 else None,
            "maximum": float(data.max()) if len(data) > 0 else None,
            "standard_deviation": round(float(data.std()), 2) if len(data) > 1 else None
        }

    return {
        "total_numerical_columns": len(numerical_df.columns),
        "columns": result
    }


def get_categorical_columns_analysis():

    df = load_dataset()

    categorical_df = df.select_dtypes(
        include=["object", "category", "bool"]
    )

    result = {}

    for column in categorical_df.columns:

        counts = (
            categorical_df[column]
            .fillna("Missing")
            .astype(str)
            .value_counts()
            .head(10)
        )

        result[column] = [
            {
                "category": str(category),
                "count": int(count)
            }
            for category, count in counts.items()
        ]

    return {
        "total_categorical_columns": len(categorical_df.columns),
        "columns": result
    }


def get_correlation_analysis():

    df = load_dataset()

    numerical_df = df.select_dtypes(include="number")

    correlation_matrix = numerical_df.corr().round(2)

    correlation_matrix = correlation_matrix.astype(object).where(
        correlation_matrix.notna(), None
    )

    return {
        "columns": numerical_df.columns.tolist(),
        "correlation_matrix": correlation_matrix.to_dict()
    }


def get_exam_score_distribution():

    df = load_dataset()

    if "Exam_Score" not in df.columns:
        raise ValueError("Exam_Score column not found")

    scores = pd.to_numeric(
        df["Exam_Score"], errors="coerce"
    ).dropna()

    score_frequency = scores.value_counts().sort_index()

    return {
        "total_students": int(len(scores)),
        "average_score": round(float(scores.mean()), 2),
        "median_score": round(float(scores.median()), 2),
        "highest_score": float(scores.max()) if len(scores) > 0 else None,
        "lowest_score": float(scores.min()) if len(scores) > 0 else None,
        "score_distribution": [
            {
                "score": float(score),
                "students": int(count)
            }
            for score, count in score_frequency.items()
        ]
    }


def get_column_visualization(column_name):

    df = load_dataset()

    if column_name not in df.columns:
        raise ValueError(f"Column '{column_name}' not found")

    column_data = df[column_name]

    if pd.api.types.is_numeric_dtype(column_data):

        data = column_data.dropna()

        if data.empty:
            return {
                "column": column_name,
                "chart_type": "histogram",
                "labels": [],
                "values": []
            }

        distribution = pd.cut(data, bins=10).value_counts().sort_index()

        return {
            "column": column_name,
            "chart_type": "histogram",
            "labels": [str(interval) for interval in distribution.index],
            "values": [int(count) for count in distribution.values]
        }

    else:

        distribution = (
            column_data
            .fillna("Missing")
            .astype(str)
            .value_counts()
            .head(10)
        )

        return {
            "column": column_name,
            "chart_type": "bar",
            "labels": distribution.index.tolist(),
            "values": [int(count) for count in distribution.values]
        }
