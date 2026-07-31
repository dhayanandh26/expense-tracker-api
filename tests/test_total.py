"""Tests for total expense calculations (GET /expenses/total, GET /expenses/total/{category})."""

def test_totals_when_empty(client):
    res_overall = client.get("/expenses/total")
    assert res_overall.status_code == 200
    assert res_overall.json() == {"total": 0}

    res_cat = client.get("/expenses/total/Food")
    assert res_cat.status_code == 200
    assert res_cat.json() == {"category": "Food", "total": 0}


def test_overall_total(client):
    client.post("/expenses", json={"title": "Pizza", "amount": 250, "category": "Food", "date": "2026-07-31"})
    client.post("/expenses", json={"title": "Keyboard", "amount": 1200, "category": "Electronics", "date": "2026-07-31"})

    res = client.get("/expenses/total")
    assert res.status_code == 200
    assert res.json() == {"total": 1450}


def test_category_total(client):
    client.post("/expenses", json={"title": "Pizza", "amount": 250, "category": "Food", "date": "2026-07-31"})
    client.post("/expenses", json={"title": "Burger", "amount": 150, "category": "Food", "date": "2026-07-31"})
    client.post("/expenses", json={"title": "Keyboard", "amount": 1200, "category": "Electronics", "date": "2026-07-31"})

    res_food = client.get("/expenses/total/Food")
    assert res_food.status_code == 200
    assert res_food.json() == {"category": "Food", "total": 400}

    res_elec = client.get("/expenses/total/Electronics")
    assert res_elec.status_code == 200
    assert res_elec.json() == {"category": "Electronics", "total": 1200}
