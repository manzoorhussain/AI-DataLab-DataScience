
from fastapi import APIRouter, HTTPException
from app.services.cleaning_service import (
    get_missing_values_report,
    clean_missing_values
)

router = APIRouter(
    prefix="/api/cleaning",
    tags=["Data Cleaning"]
)


@router.get(
    "/missing-values-report",
    summary="Missing Values Report",
    description="Dataset mein missing values ki total quantity aur column-wise details return karta hai."
)
def missing_values_report():

    return get_missing_values_report()


@router.post(
    "/missing-values",
    summary="Clean Missing Values",
    description="Selected strategy ke mutabiq missing values clean karta hai aur cleaned CSV separately save karta hai."
)
def missing_values_cleaning(strategy: str):

    try:
        return clean_missing_values(strategy)

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )




