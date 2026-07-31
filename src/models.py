import datetime
from typing import Union
from pydantic import BaseModel, Field, field_validator


class ExpenseBase(BaseModel):
    """Base schema for expense data."""
    title: str = Field(..., min_length=2, description="Title of the expense (minimum 2 characters).")
    amount: Union[float, int] = Field(..., gt=0, description="Expense amount (must be positive).")
    category: str = Field(..., min_length=1, description="Expense category.")
    date: datetime.date = Field(..., description="Date of the expense in valid ISO format (YYYY-MM-DD).")

    @field_validator("title")
    @classmethod
    def validate_title(cls, value: str) -> str:
        stripped = value.strip()
        if len(stripped) < 2:
            raise ValueError("Title must contain at least 2 non-whitespace characters.")
        return stripped

    @field_validator("category")
    @classmethod
    def validate_category(cls, value: str) -> str:
        stripped = value.strip()
        if not stripped:
            raise ValueError("Category cannot be empty.")
        return stripped


class ExpenseCreate(ExpenseBase):
    """Schema for creating a new expense."""
    pass


class ExpenseResponse(ExpenseBase):
    """Schema for expense response including auto-generated ID."""
    id: int = Field(..., description="Unique auto-generated integer ID.")


class TotalResponse(BaseModel):
    """Schema for overall total expenses response."""
    total: Union[float, int] = Field(..., description="Total sum of all expenses.")


class CategoryTotalResponse(BaseModel):
    """Schema for category total expenses response."""
    category: str = Field(..., description="Category name.")
    total: Union[float, int] = Field(..., description="Total sum of expenses in this category.")


class MessageResponse(BaseModel):
    """Schema for generic success message response."""
    message: str = Field(..., description="Confirmation message.")
