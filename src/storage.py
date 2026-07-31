"""JSON File Storage engine for Expense Tracker API."""

import json
import os
import tempfile
from pathlib import Path
from typing import Any, Dict, List, Optional, Union

from src.utils import DataCorruptionError, normalize_category, serialize_expense

DEFAULT_DATA_DIR = Path(__file__).resolve().parent.parent / "data"
DEFAULT_FILE_PATH = DEFAULT_DATA_DIR / "expenses.json"


def get_storage_path(filepath: Optional[Path] = None) -> Path:
    """Return configured storage path or default data/expenses.json path."""
    if filepath is not None:
        return Path(filepath)
    env_path = os.getenv("EXPENSES_FILE_PATH")
    if env_path:
        return Path(env_path)
    return DEFAULT_FILE_PATH


def load_data(filepath: Optional[Path] = None) -> List[Dict[str, Any]]:
    """
    Load all expenses from the JSON storage file.
    Creates file with [] if it does not exist.
    Raises DataCorruptionError if JSON is invalid or non-list.
    """
    target_path = get_storage_path(filepath)

    if not target_path.exists():
        target_path.parent.mkdir(parents=True, exist_ok=True)
        save_data([], filepath=target_path)
        return []

    try:
        with open(target_path, "r", encoding="utf-8") as f:
            content = f.read().strip()
            if not content:
                return []
            data = json.loads(content)
            if not isinstance(data, list):
                raise DataCorruptionError("JSON content root is not a list.")
            return data
    except json.JSONDecodeError as exc:
        raise DataCorruptionError(f"Corrupted JSON file: {exc}") from exc
    except Exception as exc:
        if isinstance(exc, DataCorruptionError):
            raise
        raise DataCorruptionError(f"Error reading JSON storage file: {exc}") from exc


def save_data(expenses: List[Dict[str, Any]], filepath: Optional[Path] = None) -> None:
    """
    Save expenses list atomically to JSON file to prevent file corruption.
    """
    target_path = get_storage_path(filepath)
    target_path.parent.mkdir(parents=True, exist_ok=True)

    temp_dir = target_path.parent
    with tempfile.NamedTemporaryFile("w", dir=temp_dir, delete=False, encoding="utf-8") as tf:
        json.dump(expenses, tf, indent=2, ensure_ascii=False)
        temp_name = tf.name

    os.replace(temp_name, target_path)


def create_expense(expense_data: Dict[str, Any], filepath: Optional[Path] = None) -> Dict[str, Any]:
    """
    Create a new expense with an automatically generated unique integer ID.
    """
    expenses = load_data(filepath=filepath)

    existing_ids = [e.get("id", 0) for e in expenses if isinstance(e.get("id"), int)]
    new_id = max(existing_ids, default=0) + 1

    serialized = serialize_expense(expense_data)
    serialized["id"] = new_id

    expenses.append(serialized)
    save_data(expenses, filepath=filepath)
    return serialized


def delete_expense(expense_id: int, filepath: Optional[Path] = None) -> bool:
    """
    Delete an expense by ID. Returns True if deleted, False if ID not found.
    """
    expenses = load_data(filepath=filepath)
    initial_count = len(expenses)
    expenses = [e for e in expenses if e.get("id") != expense_id]

    if len(expenses) == initial_count:
        return False

    save_data(expenses, filepath=filepath)
    return True


def filter_by_category(category: str, filepath: Optional[Path] = None) -> List[Dict[str, Any]]:
    """
    Return list of expenses belonging to specified category (case-insensitive match).
    Returns empty list if category does not exist.
    """
    expenses = load_data(filepath=filepath)
    target_norm = normalize_category(category)
    return [
        e for e in expenses
        if normalize_category(str(e.get("category", ""))) == target_norm
    ]


def calculate_total(filepath: Optional[Path] = None) -> Union[float, int]:
    """
    Calculate and return the overall total amount across all expenses.
    """
    expenses = load_data(filepath=filepath)
    total = sum(e.get("amount", 0) for e in expenses)
    return round(total, 2) if isinstance(total, float) else total


def calculate_total_by_category(category: str, filepath: Optional[Path] = None) -> Union[float, int]:
    """
    Calculate and return the total expense sum for a specific category.
    """
    category_expenses = filter_by_category(category, filepath=filepath)
    total = sum(e.get("amount", 0) for e in category_expenses)
    return round(total, 2) if isinstance(total, float) else total
