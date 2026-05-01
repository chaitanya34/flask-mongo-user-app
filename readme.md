# User Management API — Flask + MongoDB (PyMongo)

## Quick Start (Docker)

```bash
docker compose up --build
```

API runs at: http://localhost:5000

---

## Run Locally

```bash
# Create and activate virtual environment
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows

# Install dependencies
pip install -r requirements.txt

# Run the app
python main.py
```

Set `MONGO_URL` env variable to point to your MongoDB instance:
```bash
export MONGO_URL=mongodb://localhost:27017
```

---

## API Endpoints

| Method | Endpoint        | Description    |
|--------|-----------------|----------------|
| POST   | `/users`        | Create a user  |
| GET    | `/users`        | List all users |
| GET    | `/users/<id>`   | Get one user   |
| DELETE | `/users/<id>`   | Delete a user  |

---

## Example cURL Commands

**Create user**
```bash
curl -X POST http://localhost:5000/users \
  -H "Content-Type: application/json" \
  -d '{"name": "Alice", "email": "alice@example.com", "age": 30}'
```

**List users**
```bash
curl http://localhost:5000/users
```

**Get user by ID**
```bash
curl http://localhost:5000/users/<id>
```

**Delete user**
```bash
curl -X DELETE http://localhost:5000/users/<id>
```