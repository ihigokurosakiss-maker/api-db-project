from flask import Flask, request, jsonify
import psycopg2

app = Flask(__name__)

conn = psycopg2.connect(
    dbname="postgres",
    user="postgres",
    password="1234",
    host="localhost",
    port="5432"
)

@app.route("/users", methods=["POST"])
def create_user():
    data = request.json

    cur = conn.cursor()
    cur.execute(
        "INSERT INTO users (name, email) VALUES (%s, %s) RETURNING id",
        (data["name"], data["email"])
    )
    user_id = cur.fetchone()[0]
    conn.commit()

    return jsonify({
        "id": user_id,
        "name": data["name"],
        "email": data["email"]
    }), 201


if __name__ == "__main__":
    app.run(debug=True)