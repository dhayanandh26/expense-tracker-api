"""Tests for deleting expenses (DELETE /expenses/{id})."""

def test_delete_expense_success(client):
    # Add expense
    res_create = client.post(
        "/expenses",
        json={"title": "Books", "amount": 500, "category": "Education", "date": "2026-07-31"}
    )
    expense_id = res_create.json()["id"]

    # Delete expense
    res_del = client.delete(f"/expenses/{expense_id}")
    assert res_del.status_code == 200
    assert res_del.json() == {"message": "Expense deleted successfully"}

    # Verify list is empty
    res_get = client.get("/expenses")
    assert res_get.json() == []


def test_delete_non_existent_expense(client):
    res = client.delete("/expenses/9999")
    assert res.status_code == 404
    assert res.json()["detail"] == "Expense with ID 9999 not found"


def test_delete_invalid_id_format(client):
    res = client.delete("/expenses/invalid-id")
    assert res.status_code == 422
