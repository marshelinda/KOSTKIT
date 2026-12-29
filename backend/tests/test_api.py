ADMIN_EMAIL = "admin@kostkit.com"
PASSWORD = "password123"


def register(client, email, name="Tester"):
    return client.post(
        "/register",
        json={"name": name, "email": email, "password": PASSWORD},
    )


def auth_headers(client, email):
    res = client.post("/login", data={"username": email, "password": PASSWORD})
    assert res.status_code == 200
    return {"Authorization": f"Bearer {res.json()['access_token']}"}


def make_admin(client):
    register(client, ADMIN_EMAIL, name="Admin")
    return auth_headers(client, ADMIN_EMAIL)


def make_customer(client, email="customer@kostkit.com"):
    register(client, email)
    return auth_headers(client, email)


def make_product(client, admin, stock=5, price=100000):
    category = client.post(
        "/categories", json={"name": "Room Essentials"}, headers=admin
    ).json()
    res = client.post(
        "/products",
        json={
            "name": "Lampu Belajar",
            "description": "Lampu meja",
            "price": price,
            "stock": stock,
            "category_id": category["id"],
            "condition": "New",
        },
        headers=admin,
    )
    assert res.status_code == 200
    return res.json()


# ---------- Autentikasi ----------
def test_register_creates_customer(client):
    res = register(client, "baru@kostkit.com")
    assert res.status_code == 200
    data = res.json()
    assert data["role"] == "customer"
    assert "password" not in data and "password_hash" not in data


def test_admin_email_gets_admin_role(client):
    res = register(client, ADMIN_EMAIL, name="Admin")
    assert res.json()["role"] == "admin"


def test_duplicate_email_is_rejected(client):
    register(client, "sama@kostkit.com")
    res = register(client, "sama@kostkit.com")
    assert res.status_code == 400


def test_login_and_me(client):
    register(client, "user@kostkit.com")
    headers = auth_headers(client, "user@kostkit.com")
    res = client.get("/me", headers=headers)
    assert res.status_code == 200
    assert res.json()["email"] == "user@kostkit.com"


def test_login_with_wrong_password_fails(client):
    register(client, "user@kostkit.com")
    res = client.post(
        "/login", data={"username": "user@kostkit.com", "password": "salah"}
    )
    assert res.status_code == 401


def test_me_requires_token(client):
    assert client.get("/me").status_code == 401


# ---------- Hak akses (RBAC) ----------
def test_products_are_public(client):
    assert client.get("/products").status_code == 200


def test_create_product_requires_login(client):
    res = client.post("/products", json={"name": "X", "price": 1000})
    assert res.status_code == 401


def test_customer_cannot_create_product(client):
    customer = make_customer(client)
    res = client.post(
        "/products", json={"name": "X", "price": 1000}, headers=customer
    )
    assert res.status_code == 403


def test_admin_can_manage_products(client):
    admin = make_admin(client)
    product = make_product(client, admin)

    updated = client.put(
        f"/products/{product['id']}",
        json={"name": "Lampu Baru", "price": 90000, "stock": 3},
        headers=admin,
    )
    assert updated.status_code == 200
    assert updated.json()["name"] == "Lampu Baru"

    deleted = client.delete(f"/products/{product['id']}", headers=admin)
    assert deleted.status_code == 200
    assert client.get(f"/products/{product['id']}").status_code == 404


def test_customer_cannot_list_all_orders(client):
    customer = make_customer(client)
    assert client.get("/orders", headers=customer).status_code == 403


# ---------- Pesanan ----------
def test_order_calculates_total_and_reduces_stock(client):
    admin = make_admin(client)
    product = make_product(client, admin, stock=5, price=100000)
    customer = make_customer(client)

    res = client.post(
        "/orders",
        json={
            "address": "Jl. Mawar No. 5",
            "items": [{"product_id": product["id"], "quantity": 2}],
        },
        headers=customer,
    )
    assert res.status_code == 200
    order = res.json()
    assert order["total"] == 200000
    assert order["status"] == "pending"
    assert order["payment_status"] == "unpaid"

    stock = client.get(f"/products/{product['id']}").json()["stock"]
    assert stock == 3


def test_order_is_rejected_when_stock_is_not_enough(client):
    admin = make_admin(client)
    product = make_product(client, admin, stock=1)
    customer = make_customer(client)

    res = client.post(
        "/orders",
        json={
            "address": "Jl. Mawar No. 5",
            "items": [{"product_id": product["id"], "quantity": 5}],
        },
        headers=customer,
    )
    assert res.status_code == 400


def test_order_requires_login(client):
    res = client.post("/orders", json={"address": "x", "items": []})
    assert res.status_code == 401


def test_customer_only_sees_and_pays_own_orders(client):
    admin = make_admin(client)
    product = make_product(client, admin)
    owner = make_customer(client, "pemilik@kostkit.com")
    other = make_customer(client, "lain@kostkit.com")

    order = client.post(
        "/orders",
        json={
            "address": "Jl. Mawar No. 5",
            "items": [{"product_id": product["id"], "quantity": 1}],
        },
        headers=owner,
    ).json()

    assert len(client.get("/orders/me", headers=owner).json()) == 1
    assert client.get("/orders/me", headers=other).json() == []
    assert client.post(f"/orders/{order['id']}/pay", headers=other).status_code == 404

    paid = client.post(f"/orders/{order['id']}/pay", headers=owner)
    assert paid.status_code == 200
    assert paid.json()["payment_status"] == "paid"


def test_admin_can_update_order_status(client):
    admin = make_admin(client)
    product = make_product(client, admin)
    customer = make_customer(client)

    order = client.post(
        "/orders",
        json={
            "address": "Jl. Mawar No. 5",
            "items": [{"product_id": product["id"], "quantity": 1}],
        },
        headers=customer,
    ).json()

    denied = client.put(
        f"/orders/{order['id']}/status",
        json={"status": "shipped"},
        headers=customer,
    )
    assert denied.status_code == 403

    ok = client.put(
        f"/orders/{order['id']}/status",
        json={"status": "shipped"},
        headers=admin,
    )
    assert ok.status_code == 200
    assert ok.json()["status"] == "shipped"

    invalid = client.put(
        f"/orders/{order['id']}/status",
        json={"status": "ngawur"},
        headers=admin,
    )
    assert invalid.status_code == 400

    listing = client.get("/orders", headers=admin).json()
    assert listing[0]["customer_email"] == "customer@kostkit.com"

    assert listing[0]["customer_email"] == "customer@kostkit.com"