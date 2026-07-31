"""Utility functions and custom exceptions for Expense Tracker API."""

from typing import Any, Dict


class DataCorruptionError(Exception):
    """Custom exception raised when the JSON storage file contains invalid or corrupted JSON."""
    pass


def normalize_category(category: str) -> str:
    """Normalize category string by stripping leading/trailing whitespace and lowercasing."""
    return category.strip().lower()


def serialize_expense(expense: Dict[str, Any]) -> Dict[str, Any]:
    """Convert dates and numeric values in expense dictionary into JSON serializable format."""
    item = expense.copy()
    if "date" in item and not isinstance(item["date"], str):
        item["date"] = str(item["date"])
    return item
