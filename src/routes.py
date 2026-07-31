"""API Router endpoints for Expense Tracker."""

from typing import List
from fastapi import APIRouter, HTTPException, status

from src.models import (
    CategoryTotalResponse,
    ExpenseCreate,
    ExpenseResponse,
    MessageResponse,
    TotalResponse,
)
from src import storage

router = APIRouter(prefix="/expenses", tags=["Expenses"])


@router.post(
    "",
    response_model=ExpenseResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new expense",
)
def create_expense_endpoint(expense_in: ExpenseCreate):
    """Create a new expense entry with auto-generated integer ID."""
    data = expense_in.model_dump()
    created = storage.create_expense(data)
    return created


@router.get(
    "",
    response_model=List[ExpenseResponse],
    status_code=status.HTTP_200_OK,
    summary="Get all expenses",
)
def get_expenses_endpoint():
    """Retrieve list of all recorded expenses."""
    return storage.load_data()


@router.get(
    "/category/{category}",
    response_model=List[ExpenseResponse],
    status_code=status.HTTP_200_OK,
    summary="Get expenses by category",
)
def get_expenses_by_category_endpoint(category: str):
    """Retrieve expenses filtered by category (returns empty list if none found)."""
    return storage.filter_by_category(category)


@router.get(
    "/total",
    response_model=TotalResponse,
    status_code=status.HTTP_200_OK,
    summary="Get overall expense total",
)
def get_total_endpoint():
    """Calculate and return overall total sum of all expenses."""
    total = storage.calculate_total()
    return {"total": total}


@router.get(
    "/total/{category}",
    response_model=CategoryTotalResponse,
    status_code=status.HTTP_200_OK,
    summary="Get expense total for a category",
)
def get_total_by_category_endpoint(category: str):
    """Calculate and return expense total sum for a specific category."""
    total = storage.calculate_total_by_category(category)
    return {"category": category, "total": total}


@router.delete(
    "/{id}",
    response_model=MessageResponse,
    status_code=status.HTTP_200_OK,
    summary="Delete an expense",
)
def delete_expense_endpoint(id: int):
    """Delete an expense record by its unique integer ID."""
    success = storage.delete_expense(id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Expense with ID {id} not found",
        )
    return {"message": "Expense deleted successfully"}
