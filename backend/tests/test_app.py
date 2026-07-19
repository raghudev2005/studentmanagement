from fastapi.testclient import TestClient
from backend.app import app

client = TestClient(app)

def test_list_students():
    response = client.get("/students")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_create_student():
    payload = {
        "first_name": "Charlie",
        "last_name": "Brown",
        "email": "charlie.brown@example.com",
        "grade": "B+"
    }
    response = client.post("/students", json=payload)
    assert response.status_code == 201
    body = response.json()
    assert body["first_name"] == payload["first_name"]
    assert body["email"] == payload["email"]


def test_update_student():
    response = client.put("/students/1", json={"grade": "A+"})
    assert response.status_code == 200
    assert response.json()["grade"] == "A+"


def test_delete_student():
    create_response = client.post("/students", json={
        "first_name": "Daisy",
        "last_name": "Miller",
        "email": "daisy.miller@example.com",
        "grade": "B"
    })
    student_id = create_response.json()["id"]
    delete_response = client.delete(f"/students/{student_id}")
    assert delete_response.status_code == 204
    not_found_response = client.get(f"/students/{student_id}")
    assert not_found_response.status_code == 404
