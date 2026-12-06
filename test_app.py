from calc_app import app


def test_add():
    response = app.test_client().get("/add/2/3")
    assert response.json == {"result": 5}


def test_subtract():
    response = app.test_client().get("/subtract/5/3")
    assert response.json == {"result": 2}
