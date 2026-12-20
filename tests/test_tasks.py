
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


# Testing that a user cannot create a task with an empty title
def test_create_task_empty_title(client):

    response = client.post(
        "/api/tasks",
        json={
            "title": "",
            "description": "This should fail"
        }
    )

    assert response.status_code == 422



    # Testing that a user cannot create a task without a title
def test_create_task_missing_title(client):

    response = client.post(
        "/api/tasks",
        json={
            "description": "No title provided"
        }
    )

    assert response.status_code == 422


    # Testing to see that a non existent task does not update
def test_update_nonexistent_task(client):

    response = client.put(
        "/api/tasks/999",
        json={
            "title": "Updated title"
        }
    )

    assert response.status_code == 404


# Testing to see that a non existent task cannot be deleted
def test_delete_nonexistent_task(client):

    response = client.delete("/api/tasks/999")

    assert response.status_code == 404



    # Testing to see if completed tasks are filtered
def test_filter_completed_tasks(client):

    # Create two tasks
    client.post("/api/tasks", json={
        "title": "Completed task",
        "description": "Finished"
    })

    client.post("/api/tasks", json={
        "title": "Pending task",
        "description": "Not finished"
    })

    # Mark the first task as completed
    client.put("/api/tasks/1", json={
        "completed": True
    })

    # Retrieve completed tasks only
    response = client.get("/api/tasks?completed=true")

    assert response.status_code == 200

    tasks = response.json()

    assert len(tasks) == 1
    assert tasks[0]["title"] == "Completed task"
    assert tasks[0]["completed"] is True
