"""Tests for filtering expenses by category (GET /expenses/category/{category})."""

def test_filter_by_category_success(client):
    client.post("/expenses", json={"title": "Pizza", "amount": 250, "category": "Food", "date": "2026-07-31"})
    client.post("/expenses", json={"title": "Burger", "amount": 150, "category": "Food", "date": "2026-07-31"})
    client.post("/expenses", json={"title": "Bus", "amount": 50, "category": "Transport", "date": "2026-07-31"})

    # Exact category match
    res_food = client.get("/expenses/category/Food")
    assert res_food.status_code == 200
    food_items = res_food.json()
    assert len(food_items) == 2
    assert all(item["category"] == "Food" for item in food_items)

    # Case-insensitive category match
    res_food_lower = client.get("/expenses/category/food")
    assert res_food_lower.status_code == 200
    assert len(res_food_lower.json()) == 2


def test_filter_by_non_existent_category(client):
    client.post("/expenses", json={"title": "Pizza", "amount": 250, "category": "Food", "date": "2026-07-31"})

    res = client.get("/expenses/category/NonExistentCategory")
    assert res.status_code == 200
    assert res.json() == []
