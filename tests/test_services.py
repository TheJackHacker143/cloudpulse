def test_create_service(client, auth_headers):
    """Test creating a monitored service."""
    response = client.post("/services/", json={
        "name": "My API",
        "url": "https://api.example.com",
        "description": "Main production API"
    }, headers=auth_headers)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "My API"
    assert data["url"] == "https://api.example.com"
    assert data["is_active"] is True


def test_create_service_unauthenticated(client):
    """Test that creating a service without token fails."""
    response = client.post("/services/", json={
        "name": "My API",
        "url": "https://api.example.com"
    })
    assert response.status_code == 401


def test_list_services(client, auth_headers):
    """Test listing all services for the current user."""
    # Create two services first
    client.post("/services/", json={"name": "Service A", "url": "https://a.com"}, headers=auth_headers)
    client.post("/services/", json={"name": "Service B", "url": "https://b.com"}, headers=auth_headers)

    response = client.get("/services/", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2


def test_get_service_by_id(client, auth_headers):
    """Test fetching a single service by ID."""
    create_response = client.post("/services/", json={
        "name": "Single Service",
        "url": "https://single.com"
    }, headers=auth_headers)
    service_id = create_response.json()["id"]

    response = client.get(f"/services/{service_id}", headers=auth_headers)
    assert response.status_code == 200
    assert response.json()["id"] == service_id


def test_get_service_not_found(client, auth_headers):
    """Test that fetching a non-existent service returns 404."""
    response = client.get("/services/9999", headers=auth_headers)
    assert response.status_code == 404


def test_update_service(client, auth_headers):
    """Test updating a service's name."""
    create_response = client.post("/services/", json={
        "name": "Old Name",
        "url": "https://example.com"
    }, headers=auth_headers)
    service_id = create_response.json()["id"]

    update_response = client.put(f"/services/{service_id}", json={
        "name": "New Name"
    }, headers=auth_headers)
    assert update_response.status_code == 200
    assert update_response.json()["name"] == "New Name"


def test_delete_service(client, auth_headers):
    """Test deleting a service."""
    create_response = client.post("/services/", json={
        "name": "To Delete",
        "url": "https://delete.com"
    }, headers=auth_headers)
    service_id = create_response.json()["id"]

    delete_response = client.delete(f"/services/{service_id}", headers=auth_headers)
    assert delete_response.status_code == 204

    # Verify it's actually gone
    get_response = client.get(f"/services/{service_id}", headers=auth_headers)
    assert get_response.status_code == 404


def test_user_cannot_access_other_users_service(client):
    """Test that a user cannot access another user's services."""
    # Register user 1
    client.post("/auth/register", json={
        "username": "user1", "email": "u1@example.com", "password": "pass1"
    })
    login1 = client.post("/auth/login", json={"username": "user1", "password": "pass1"})
    headers1 = {"Authorization": f"Bearer {login1.json()['access_token']}"}

    # Register user 2
    client.post("/auth/register", json={
        "username": "user2", "email": "u2@example.com", "password": "pass2"
    })
    login2 = client.post("/auth/login", json={"username": "user2", "password": "pass2"})
    headers2 = {"Authorization": f"Bearer {login2.json()['access_token']}"}

    # User 1 creates a service
    create_response = client.post("/services/", json={
        "name": "User1 Service", "url": "https://u1service.com"
    }, headers=headers1)
    service_id = create_response.json()["id"]

    # User 2 tries to access user 1's service
    response = client.get(f"/services/{service_id}", headers=headers2)
    assert response.status_code == 404
