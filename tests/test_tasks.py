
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






