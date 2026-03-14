import requests

BASE = "http://127.0.0.1:8000"

# Teacher login
teacher_login = requests.post(f"{BASE}/api/auth/login", json={
    "email": "teacher@askcampus.com",
    "password": "teacher123"
})
teacher_token = teacher_login.json()["access_token"]
teacher_headers = {"Authorization": f"Bearer {teacher_token}"}
print("✅ Teacher Login successful")

# View doubts
doubts = requests.get(f"{BASE}/api/teacher/doubts", headers=teacher_headers)
print("✅ View Doubts:", doubts.json())

# Answer the doubt
answer = requests.post(f"{BASE}/api/teacher/doubts/1/answer",
    json={"content": "Pythagoras theorem states that a² + b² = c²"},
    headers=teacher_headers
)
print("Status:", answer.status_code)
print("✅ Answer:", answer.json())