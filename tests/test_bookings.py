"""API tests for the booking endpoints."""

from fastapi.testclient import TestClient


def test_health(client: TestClient):
    response = client.get("/api/health")
    assert response.status_code == 200
    body = response.json()
    assert body["ok"] is True
    assert "it-notice" in body["consult_types"]
    assert "property" in body["consult_types"]
    assert "others" in body["consult_types"]


def test_create_booking_success(client: TestClient, valid_payload: dict):
    response = client.post("/api/bookings", json=valid_payload)
    assert response.status_code == 201

    body = response.json()
    assert body["ok"] is True
    assert body["id"] >= 1
    assert body["reference"] == 1000 + body["id"] - 1
    assert body["email"]["enabled"] is False  # SMTP not configured in tests
    assert body["email"]["owner"] == "skipped"


def test_reference_numbers_start_at_1000(client: TestClient, valid_payload: dict):
    first = client.post("/api/bookings", json=valid_payload).json()
    second = client.post("/api/bookings", json=valid_payload).json()

    assert first["reference"] == 1000
    assert second["reference"] == 1001


def test_create_booking_without_email(client: TestClient, valid_payload: dict):
    payload = {**valid_payload, "email": None}
    response = client.post("/api/bookings", json=payload)
    assert response.status_code == 201
    assert response.json()["email"]["customer"] == "skipped"


def test_create_booking_stores_location(
    client: TestClient, valid_payload: dict, admin_headers: dict[str, str]
):
    created = client.post("/api/bookings", json=valid_payload).json()

    booking = client.get(f"/api/bookings/{created['id']}", headers=admin_headers).json()
    assert booking["country"] == "India"
    assert booking["city"] == "Hyderabad"


def test_create_booking_location_optional(client: TestClient, valid_payload: dict):
    payload = {**valid_payload, "country": "", "city": ""}
    response = client.post("/api/bookings", json=payload)
    assert response.status_code == 201


def test_create_booking_blank_email_treated_as_none(client: TestClient, valid_payload: dict):
    payload = {**valid_payload, "email": ""}
    response = client.post("/api/bookings", json=payload)
    assert response.status_code == 201


def test_create_booking_validation_errors(client: TestClient):
    response = client.post("/api/bookings", json={"name": "A", "phone": "x"})
    assert response.status_code == 422
    detail = response.json()["detail"]
    assert isinstance(detail, list)
    fields = {err["loc"][-1] for err in detail}
    assert {"name", "phone", "consult_type", "message"} <= fields


def test_create_booking_invalid_consult_type(client: TestClient, valid_payload: dict):
    payload = {**valid_payload, "consult_type": "bogus"}
    response = client.post("/api/bookings", json=payload)
    assert response.status_code == 422


def test_create_booking_invalid_email(client: TestClient, valid_payload: dict):
    payload = {**valid_payload, "email": "not-an-email"}
    response = client.post("/api/bookings", json=payload)
    assert response.status_code == 422


def test_create_booking_short_message(client: TestClient, valid_payload: dict):
    payload = {**valid_payload, "message": "too short"}
    response = client.post("/api/bookings", json=payload)
    assert response.status_code == 422


def test_admin_list_requires_token(client: TestClient):
    assert client.get("/api/bookings").status_code == 401
    assert client.get("/api/bookings", headers={"x-admin-token": "wrong"}).status_code == 401


def test_admin_list_and_get(
    client: TestClient, valid_payload: dict, admin_headers: dict[str, str]
):
    created = client.post("/api/bookings", json=valid_payload).json()

    listing = client.get("/api/bookings", headers=admin_headers)
    assert listing.status_code == 200
    body = listing.json()
    assert body["total"] == 1
    assert body["bookings"][0]["id"] == created["id"]
    assert body["bookings"][0]["reference"] == created["reference"]
    assert body["bookings"][0]["status"] == "new"

    single = client.get(f"/api/bookings/{created['id']}", headers=admin_headers)
    assert single.status_code == 200
    assert single.json()["name"] == valid_payload["name"]


def test_admin_get_missing_booking(client: TestClient, admin_headers: dict[str, str]):
    assert client.get("/api/bookings/999", headers=admin_headers).status_code == 404


def test_admin_update_status(
    client: TestClient, valid_payload: dict, admin_headers: dict[str, str]
):
    created = client.post("/api/bookings", json=valid_payload).json()

    response = client.patch(
        f"/api/bookings/{created['id']}",
        json={"status": "contacted"},
        headers=admin_headers,
    )
    assert response.status_code == 200
    assert response.json()["status"] == "contacted"


def test_admin_update_invalid_status(
    client: TestClient, valid_payload: dict, admin_headers: dict[str, str]
):
    created = client.post("/api/bookings", json=valid_payload).json()
    response = client.patch(
        f"/api/bookings/{created['id']}",
        json={"status": "nonsense"},
        headers=admin_headers,
    )
    assert response.status_code == 422


def test_admin_filter_by_status(
    client: TestClient, valid_payload: dict, admin_headers: dict[str, str]
):
    created = client.post("/api/bookings", json=valid_payload).json()
    client.patch(
        f"/api/bookings/{created['id']}",
        json={"status": "scheduled"},
        headers=admin_headers,
    )

    scheduled = client.get("/api/bookings?status=scheduled", headers=admin_headers).json()
    assert scheduled["total"] == 1

    new = client.get("/api/bookings?status=new", headers=admin_headers).json()
    assert new["total"] == 0


def test_rate_limit(client: TestClient, valid_payload: dict):
    from app.core.security import rate_limiter

    rate_limiter.reset()
    codes = [client.post("/api/bookings", json=valid_payload).status_code for _ in range(6)]
    assert codes[:5] == [201] * 5
    assert codes[5] == 429
    rate_limiter.reset()


def test_static_site_served(client: TestClient):
    response = client.get("/")
    assert response.status_code == 200
    assert "FinTax Insights" in response.text


def test_unknown_api_route_returns_json_404(client: TestClient):
    response = client.get("/api/does-not-exist")
    assert response.status_code == 404
    assert response.json()["detail"] == "Not found."
