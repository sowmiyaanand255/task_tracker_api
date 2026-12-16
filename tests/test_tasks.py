import pytest
import tempfile
import os
from app import create_app


@pytest.fixture
def client():
    db_fd, db_path = tempfile.mkstemp()

    app = create_app({
        "TESTING": True,
        "DATABASE": db_path,
        "SECRET_KEY": "test-secret-key-for-pytest-123456"
    })

    with app.test_client() as client:
        yield client

    os.close(db_fd)
    os.unlink(db_path)


def register_and_login(client):
    client.post("/auth/register", json={
        "name": "Task User",
        "email": "taskuser@example.com",
        "password": "python123"
    })

    response = client.post("/auth/login", json={
        "email": "taskuser@example.com",
        "password": "python123"
    })

    token = response.get_json()["access_token"]

    return {
        "Authorization": f"Bearer {token}"
    }


def test_create_task(client):
    headers = register_and_login(client)

    response = client.post("/tasks", json={
        "title": "Finish backend assignment",
        "description": "Complete the Task Tracker API",
        "status": "pending",
        "priority": "high"
    }, headers=headers)

    assert response.status_code == 201
def test_unauthorized_access(client):

    response = client.get("/tasks")

    assert response.status_code == 401
def test_list_tasks_with_filters(client):
    headers = register_and_login(client)

    client.post("/tasks", json={
        "title": "High priority task",
        "status": "pending",
        "priority": "high"
    }, headers=headers)

    client.post("/tasks", json={
        "title": "Low priority task",
        "status": "done",
        "priority": "low"
    }, headers=headers)

    response = client.get(
        "/tasks?status=pending&priority=high&page=1&limit=10",
        headers=headers
    )

    assert response.status_code == 200

    result = response.get_json()

    assert result["total"] == 1
    assert result["page"] == 1
    assert result["limit"] == 10
    assert len(result["tasks"]) == 1
    assert result["tasks"][0]["priority"] == "high"
def test_update_task(client):
    headers = register_and_login(client)

    create_response = client.post("/tasks", json={
        "title": "Original task",
        "status": "pending",
        "priority": "low"
    }, headers=headers)

    task_id = create_response.get_json()["task_id"]

    response = client.patch(
        f"/tasks/{task_id}",
        json={
            "title": "Updated task",
            "status": "done"
        },
        headers=headers
    )

    assert response.status_code == 200
    assert response.get_json()["message"] == "Task updated successfully"
def test_delete_task(client):
    headers = register_and_login(client)

    create_response = client.post("/tasks", json={
        "title": "Task to delete",
        "status": "pending",
        "priority": "medium"
    }, headers=headers)

    task_id = create_response.get_json()["task_id"]

    response = client.delete(
        f"/tasks/{task_id}",
        headers=headers
    )

    assert response.status_code == 200
    assert response.get_json()["message"] == "Task deleted successfully"

    get_response = client.get(
        f"/tasks/{task_id}",
        headers=headers
    )

    assert get_response.status_code == 404
def test_create_task_with_invalid_status(client):
    headers = register_and_login(client)

    response = client.post("/tasks", json={
        "title": "Invalid status task",
        "status": "invalid",
        "priority": "high"
    }, headers=headers)

    assert response.status_code == 400
def test_create_task_with_invalid_priority(client):
    headers = register_and_login(client)

    response = client.post("/tasks", json={
        "title": "Invalid priority task",
        "status": "pending",
        "priority": "urgent"
    }, headers=headers)

    assert response.status_code == 400
def test_user_cannot_access_another_users_task(client):
    # First user creates a task
    user1_headers = register_and_login(client)

    create_response = client.post("/tasks", json={
        "title": "Private task",
        "status": "pending",
        "priority": "high"
    }, headers=user1_headers)

    task_id = create_response.get_json()["task_id"]

    # Register and log in a second user
    client.post("/auth/register", json={
        "name": "Other User",
        "email": "otheruser@example.com",
        "password": "python123"
    })

    login_response = client.post("/auth/login", json={
        "email": "otheruser@example.com",
        "password": "python123"
    })

    user2_headers = {
        "Authorization": f"Bearer {login_response.get_json()['access_token']}"
    }

    # Second user must not access, update, or delete the first user's task
    get_response = client.get(
        f"/tasks/{task_id}", headers=user2_headers
    )
    assert get_response.status_code == 404

    update_response = client.patch(
        f"/tasks/{task_id}",
        json={"title": "Hacked task"},
        headers=user2_headers
    )
    assert update_response.status_code == 404

    delete_response = client.delete(
        f"/tasks/{task_id}", headers=user2_headers
    )
    assert delete_response.status_code == 404

    # Original task should still belong to the first user
    check_response = client.get(
        f"/tasks/{task_id}", headers=user1_headers
    )
    assert check_response.status_code == 200
    assert check_response.get_json()["task"]["title"] == "Private task"