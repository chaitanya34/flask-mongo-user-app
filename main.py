from flask import Flask, request, jsonify
from pymongo import MongoClient
from bson import ObjectId
from bson.errors import InvalidId
import os

app = Flask(__name__)

# ---------- DB Connection ----------

MONGO_URL = os.getenv("MONGO_URL", "mongodb://localhost:27017")
client = MongoClient(MONGO_URL)
db = client["usersdb"]
users = db["users"]


# ---------- Helpers ----------

def parse_id(user_id):
    try:
        return ObjectId(user_id)
    except InvalidId:
        return None


def format_user(doc):
    return {
        "id": str(doc["_id"]),
        "name": doc["name"],
        "email": doc["email"],
        "age": doc.get("age"),
    }


# ---------- Routes ----------

@app.get("/")
def root():
    return jsonify({"message": "User Management API is running"})


@app.post("/users")
def create_user():
    body = request.get_json()

    if not body or not body.get("name") or not body.get("email"):
        return jsonify({"error": "Name and email are required"}), 400

    if users.find_one({"email": body["email"]}):
        return jsonify({"error": "Email already registered"}), 400

    result = users.insert_one({
        "name": body["name"],
        "email": body["email"],
        "age": body.get("age"),
    })

    user = users.find_one({"_id": result.inserted_id})
    return jsonify(format_user(user)), 201


@app.get("/users")
def list_users():
    all_users = users.find()
    return jsonify([format_user(u) for u in all_users])


@app.get("/users/<user_id>")
def get_user(user_id):
    oid = parse_id(user_id)
    if not oid:
        return jsonify({"error": "Invalid ID format"}), 400

    user = users.find_one({"_id": oid})
    if not user:
        return jsonify({"error": "User not found"}), 404

    return jsonify(format_user(user))


@app.delete("/users/<user_id>")
def delete_user(user_id):
    oid = parse_id(user_id)
    if not oid:
        return jsonify({"error": "Invalid ID format"}), 400

    result = users.delete_one({"_id": oid})
    if result.deleted_count == 0:
        return jsonify({"error": "User not found"}), 404

    return "", 204


# ---------- Run ----------

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)