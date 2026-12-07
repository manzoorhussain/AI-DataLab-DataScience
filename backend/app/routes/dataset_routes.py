
from fastapi import APIRouter, HTTPException

from app.services.dataset_service import (
    load_dataset_summary,
    get_dataset_statistics,
    get_missing_values_analysis,
    get_missing_values_analysis_non_zero,
    get_duplicate_records_analysis,
    get_data_quality_overview,
    get_numerical_columns_analysis,
    get_categorical_columns_analysis,
    get_correlation_analysis,
    get_exam_score_distribution,
    get_column_visualization
)


router = APIRouter(
    prefix="/api/dataset",
    tags=["Dataset Analysis"]
)


@router.get(
    "/summary",
    summary="Dataset Summary",
    description="Returns basic dataset information including total rows, total columns, column names and first five records."
)
def dataset_summary():
    return load_dataset_summary()


@router.get(
    "/statistics",
    summary="Dataset Statistics",
    description="Returns overall statistical information including total students, average exam score, highest score, lowest score, missing values and duplicate records."
)
def dataset_statistics():
    return get_dataset_statistics()


@router.get(
    "/missing-values",
    summary="Missing Values Analysis",
    description="Identifies columns containing missing values and returns their missing value counts and percentages."
)
def missing_values():
    return get_missing_values_analysis()


@router.get(
    "/missing-values-non-zero",
    summary="Missing Values Analysis (Non-Zero)",
    description="Returns only columns having missing values, along with the total number of missing values across the dataset."
)
def missing_values_non_zero():
    return get_missing_values_analysis_non_zero()


@router.get(
    "/duplicate-records",
    summary="Duplicate Records Analysis",
    description="Identifies duplicate records and returns total records, unique records, duplicate records and duplicate percentage."
)
def duplicate_records():
    return get_duplicate_records_analysis()


@router.get(
    "/data-overview",
    summary="Data Overview",
    description="Provides an overview of the dataset's overall quality, including missing values, duplicate records and complete records."
)
def get_data_overview():
    return get_data_quality_overview()


@router.get(
    "/data-quality",
    summary="Data Quality Overview",
    description="Evaluates dataset quality by calculating total cells, missing values, duplicate records and complete record percentage."
)
def data_quality():
    return get_data_quality_overview()


@router.get(
    "/numerical-analysis",
    summary="Numerical Columns Analysis",
    description="Analyzes numerical columns and calculates count, mean, median, minimum, maximum and standard deviation."
)
def numerical_analysis():
    return get_numerical_columns_analysis()


@router.get(
    "/categorical-analysis",
    summary="Categorical Columns Analysis",
    description="Analyzes categorical columns and returns the frequency of their most common categories."
)
def categorical_analysis():
    return get_categorical_columns_analysis()


@router.get(
    "/correlation",
    summary="Correlation Analysis",
    description="Calculates correlation coefficients between numerical columns to identify relationships between variables."
)
def correlation_analysis():
    return get_correlation_analysis()


@router.get(
    "/exam-score-distribution",
    summary="Exam Score Distribution",
    description="Analyzes student Exam Scores and returns average, median, highest, lowest scores and score frequencies."
)
def exam_score_distribution():
    return get_exam_score_distribution()


@router.get(
    "/visualization/{column_name}",
    summary="Column Visualization Data",
    description="Returns chart-ready labels and values for a selected dataset column. Numeric columns return histogram data and categorical columns return bar chart data."
)
def column_visualization(column_name: str):

    try:
        return get_column_visualization(column_name)

    except ValueError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )
