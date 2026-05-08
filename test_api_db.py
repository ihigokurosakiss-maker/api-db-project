import requests
import psycopg2

BASE_URL = "http://127.0.0.1:5000"

def test_create_user_and_check_db():
    payload = {
        "name": "Jhon",
        "email": "jhon@test.com"
    }

    # 1. создаём пользователя через API
    response = requests.post(f"{BASE_URL}/users", json=payload)
    data = response.json()

    assert response.status_code == 201

    user_id = data["id"]

    # 2. проверяем в базе
    conn = psycopg2.connect(
        dbname="postgres",
        user="postgres",
        password="1234",
        host="localhost"
    )

    cur = conn.cursor()
    cur.execute("SELECT name, email FROM users WHERE id = %s", (user_id,))
    db_user = cur.fetchone()

    conn.close()

    assert db_user is not None
    assert db_user[0] == payload["name"]
    assert db_user[1] == payload["email"]