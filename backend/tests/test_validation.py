def test_register_rejects_short_password(client):
    res = client.post(
        "/register",
        json={"name": "Budi", "email": "budi@kostkit.com", "password": "123"},
    )
    assert res.status_code == 422


def test_register_rejects_invalid_email(client):
    res = client.post(
        "/register",
        json={"name": "Budi", "email": "bukan-email", "password": "password123"},
    )
    assert res.status_code == 422