
# File that contains all major tests




# Positive test for creating a task
def test_create_task(client):

    response = client.post(
        "/api/tasks",
        json={
            "title": "Learn FastAPI",
            "description": "Practise building APIs"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == "Learn FastAPI"
    assert data["description"] == "Practise building APIs"
    assert data["completed"] is False


## Positive test for getting all tasks
def test_get_all_tasks(client):

    # Create two tasks
    client.post("/api/tasks", json={
        "title": "Learn Python",
        "description": "Study Python fundamentals"
    })

    client.post("/api/tasks", json={
        "title": "Learn SQL",
        "description": "Practise database queries"
    })

    # Retrieve all tasks
    response = client.get("/api/tasks")

    assert response.status_code == 200

    tasks = response.json()

    assert len(tasks) == 2
    assert tasks[0]["title"] == "Learn SQL"
    assert tasks[1]["title"] == "Learn Python"


# Positive test for retreiving a single task
def test_get_single_task(client):

    create_response = client.post("/api/tasks", json={
        "title": "Study databases",
        "description": "Learn SQLAlchemy"
    })

    task_id = create_response.json()["id"]

    response = client.get(f"/api/tasks/{task_id}")

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == task_id
    assert data["title"] == "Study databases"


# testing to retrieve a task that does not exist

def test_get_nonexistent_task(client):

    response = client.get("/api/tasks/999")

    assert response.status_code == 404

    assert response.json()["detail"] == "Task not found"


# Testing to see if a task is updated

def test_update_task(client):

    create_response = client.post("/api/tasks", json={
        "title": "Original title",
        "description": "Original description"
    })

    task_id = create_response.json()["id"]

    response = client.put(
        f"/api/tasks/{task_id}",
        json={
            "title": "Updated title",
            "completed": True
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["title"] == "Updated title"
    assert data["completed"] is True

    # Description should remain unchanged
    assert data["description"] == "Original description"



    # Testing if deleting a task works

def test_delete_task(client):

    create_response = client.post("/api/tasks", json={
        "title": "Task to delete",
        "description": "This task will be removed"
    })

    task_id = create_response.json()["id"]

    # Delete the task
    response = client.delete(f"/api/tasks/{task_id}")

    assert response.status_code == 200

    assert response.json()["message"] == "Task deleted successfully"

    # Verify that it no longer exists
    get_response = client.get(f"/api/tasks/{task_id}")

    assert get_response.status_code == 404


