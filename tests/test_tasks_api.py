def test_list_seeded_tasks(client):
    response = client.get("/api/tasks")
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 4
    assert {"title", "assignee", "priority", "status"} <= set(data[0].keys())


def test_create_task(client):
    response = client.post(
        "/api/tasks",
        json={
            "title": "Write workshop notes",
            "description": "Capture open questions",
            "assignee": "Alex Rivera",
            "priority": "medium",
            "status": "todo",
        },
    )
    assert response.status_code == 201
    body = response.json()
    assert body["title"] == "Write workshop notes"
    assert body["id"] > 0


def test_reject_blank_title(client):
    response = client.post(
        "/api/tasks",
        json={
            "title": "   ",
            "description": "",
            "assignee": "Alex Rivera",
            "priority": "low",
            "status": "todo",
        },
    )
    assert response.status_code == 422


def test_reject_unknown_assignee(client):
    response = client.post(
        "/api/tasks",
        json={
            "title": "Bad assignee",
            "description": "",
            "assignee": "Not A Member",
            "priority": "low",
            "status": "todo",
        },
    )
    assert response.status_code == 422


def test_get_and_update_task(client):
    created = client.post(
        "/api/tasks",
        json={
            "title": "Editable task",
            "description": "before",
            "assignee": "Jordan Lee",
            "priority": "low",
            "status": "todo",
        },
    ).json()

    fetched = client.get(f"/api/tasks/{created['id']}")
    assert fetched.status_code == 200
    assert fetched.json()["title"] == "Editable task"

    updated = client.put(
        f"/api/tasks/{created['id']}",
        json={
            "title": "Editable task",
            "description": "after",
            "assignee": "Jordan Lee",
            "priority": "high",
            "status": "in_progress",
        },
    )
    assert updated.status_code == 200
    body = updated.json()
    assert body["description"] == "after"
    assert body["priority"] == "high"
    assert body["status"] == "in_progress"


def test_combined_filters(client):
    response = client.get(
        "/api/tasks",
        params={"status": "todo", "priority": "high", "assignee": "Alex Rivera"},
    )
    assert response.status_code == 200
    for task in response.json():
        assert task["status"] == "todo"
        assert task["priority"] == "high"
        assert task["assignee"] == "Alex Rivera"
