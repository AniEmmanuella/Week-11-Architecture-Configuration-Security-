def test_api_requires_key(client):
    response = client.post("/tasks", json={"title": "Write tests"})
    assert response.status_code == 401

def test_create_list_complete_flow(client):
    headers = {"X-API-Key": "test-secret"}
    created = client.post("/tasks", json={"title": "Write tests"}, headers=headers)
    assert created.status_code == 201
    task_id = created.json()["id"]
    listed = client.get("/tasks", headers=headers)
    assert len(listed.json()) == 1
    completed = client.post(f"/tasks/{task_id}/complete", headers=headers)
    assert completed.status_code == 200
    assert completed.json()["completed"] is True

def test_api_rejects_blank_title(client):
    response = client.post("/tasks", json={"title": "   "}, headers={"X-API-Key": "test-secret"})
    assert response.status_code == 422
