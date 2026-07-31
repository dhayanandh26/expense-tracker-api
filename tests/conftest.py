"""Pytest configuration and shared fixtures."""

import pytest
from fastapi.testclient import TestClient

from src.main import app


@pytest.fixture
def temp_expenses_file(tmp_path, monkeypatch):
    """Fixture redirecting JSON storage to a temporary file for isolated test runs."""
    test_file = tmp_path / "test_expenses.json"
    monkeypatch.setenv("EXPENSES_FILE_PATH", str(test_file))
    return test_file


@pytest.fixture
def client(temp_expenses_file):
    """FastAPI TestClient fixture with isolated storage configuration."""
    with TestClient(app) as test_client:
        yield test_client
