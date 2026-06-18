def test_list_standards(client):
    response = client.get("/api/v1/standards")
    assert response.status_code == 200
    data = response.json()
    assert "standards" in data
    assert data["total"] >= 2


def test_root(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["name"] == "墨格 InkGrid API"
