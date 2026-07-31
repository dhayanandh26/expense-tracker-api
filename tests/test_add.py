"""Tests for adding and retrieving expenses (POST /expenses, GET /expenses)."""

def test_create_expense_success(client):
    payload = {
        "title": "Pizza",
        "amount": 250,
        "category": "Food",
        "date": "2026-07-31"
    }
    response = client.post("/expenses", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 1
    assert data["title"] == "Pizza"
    assert data["amount"] == 250
    assert data["category"] == "Food"
    assert data["date"] == "2026-07-31"


def test_create_expense_invalid_amount(client):
    # Test zero amount
    payload_zero = {
        "title": "Coffee",
        "amount": 0,
        "category": "Food",
        "date": "2026-07-31"
    }
    res_zero = client.post("/expenses", json=payload_zero)
    assert res_zero.status_code == 422

    # Test negative amount
    payload_negative = {
        "title": "Coffee",
        "amount": -50,
        "category": "Food",
        "date": "2026-07-31"
    }
    res_neg = client.post("/expenses", json=payload_negative)
    assert res_neg.status_code == 422


def test_create_expense_invalid_title(client):
    # Single character title
    payload_short = {
        "title": "A",
        "amount": 100,
        "category": "Shopping",
        "date": "2026-07-31"
    }
    res_short = client.post("/expenses", json=payload_short)
    assert res_short.status_code == 422

    # Whitespace only title
    payload_space = {
        "title": "   ",
        "amount": 100,
        "category": "Shopping",
        "date": "2026-07-31"
    }
    res_space = client.post("/expenses", json=payload_space)
    assert res_space.status_code == 422


def test_create_expense_invalid_date(client):
    payload_bad_date = {
        "title": "Movie Ticket",
        "amount": 300,
        "category": "Entertainment",
        "date": "31-07-2026"
    }
    res = client.post("/expenses", json=payload_bad_date)
    assert res.status_code == 422


def test_get_all_expenses(client):
    # Retrieve from empty storage
    res_empty = client.get("/expenses")
    assert res_empty.status_code == 200
    assert res_empty.json() == []

    # Add two expenses
    client.post("/expenses", json={"title": "Pizza", "amount": 250, "category": "Food", "date": "2026-07-31"})
    client.post("/expenses", json={"title": "Taxi", "amount": 150, "category": "Transport", "date": "2026-07-31"})

    res_list = client.get("/expenses")
    assert res_list.status_code == 200
    items = res_list.json()
    assert len(items) == 2
    assert items[0]["title"] == "Pizza"
    assert items[1]["title"] == "Taxi"
