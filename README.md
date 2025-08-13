## Todo Flask API

Simple RESTful API built with Flask and SQLAlchemy for managing users and their todo items. Uses SQLite by default.

### Requirements
- Python 3.9+ (Windows/macOS/Linux)
- pip

### Tech stack
- Flask
- Flask-SQLAlchemy (SQLAlchemy ORM)
- SQLite (file: `db.sqlite`)

## Setup

### 1) Clone the repository
```bash
git clone <your-repo-url> todo-flask
cd todo-flask
```

### 2) Create and activate a virtual environment
- Windows (PowerShell):
```powershell
py -3 -m venv .venv
.venv\Scripts\Activate
```
- macOS/Linux (bash/zsh):
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3) Install dependencies
```bash
pip install -r requirements.txt
```

### 4) Initialize the database (create tables)
Run a short Python snippet to create tables defined in `app.py`:
```bash
python -c "from app import app, db; \
from flask import current_app; \
ctx = app.app_context(); ctx.push(); \
db.create_all(); print('Database initialized'); ctx.pop()"
```

Alternatively, open a REPL:
```bash
python
>>> from app import app, db
>>> with app.app_context():
...     db.create_all()
...     print('Database initialized')
```

### 5) Run the application
```bash
python app.py
```

The API will run on `http://127.0.0.1:5000`.

### 6) Tests
This project does not include automated tests yet. You can validate endpoints with curl/Postman using the examples below.

## API Documentation

Base URL: `http://127.0.0.1:5000`

### Models
- User
  - `id_user` (int)
  - `name` (str)
  - `email` (str)
- Todo
  - `id_todo` (int)
  - `name` (str)
  - `is_active` (bool)
  - `user_id` (int, references User)

### Users

- POST `/users` — Create user
  - Request (JSON):
    ```json
    {
      "name": "budi",
      "email": "budi@example.com"
    }
    ```
  - Responses:
    - 201 Created:
      ```json
      { "id_user": 1, "name": "budi", "email": "budi@example.com" }
      ```
    - 400 Bad Request (missing/invalid fields):
      ```json
      { "error": "name and email are required!" }
      ```

- GET `/users` — List users
  - Response 200 OK (JSON array):
    ```json
    [ { "id_user": 1, "name": "budi", "email": "budi@example.com" } ]
    ```

- DELETE `/users/{user_id}` — Delete user
  - Responses:
    - 200 OK:
      ```json
      { "message": "user deleted successfully" }
      ```
    - 404 Not Found:
      ```json
      { "error": "user is not found!" }
      ```

### Todos

- POST `/todos` — Create todo
  - Request (JSON):
    ```json
    {
      "name": "Belajar Flask",
      "id_user": 1
    }
    ```
  - Responses:
    - 201 Created:
      ```json
      { "id_todo": 3, "name": "Belajar Flask", "is_active": false, "user_id": 1 }
      ```
    - 400 Bad Request (examples):
      ```json
      { "error": "name is required!" }
      { "error": "id_user is required!" }
      { "error": "id_user should be an integer!" }
      { "error": "user not found!" }
      ```

- GET `/todos` — List todos
  - Response 200 OK (JSON array):
    ```json
    [
      { "id_todo": 1, "name": "Buy milk", "is_active": false, "user_id": 1 },
      { "id_todo": 2, "name": "Write docs", "is_active": true,  "user_id": 1 }
    ]
    ```

- DELETE `/todos/{id}` — Delete todo
  - Responses:
    - 200 OK:
      ```json
      { "message": "todo deleted successfully" }
      ```
    - 404 Not Found:
      ```json
      { "error": "todo is not found!" }
      ```

## Quick curl examples

```bash
# Create user
curl -X POST http://127.0.0.1:5000/users \
  -H "Content-Type: application/json" \
  -d '{"name":"budi","email":"budi@example.com"}'

# List users
curl http://127.0.0.1:5000/users

# Create todo (user id 1)
curl -X POST http://127.0.0.1:5000/todos \
  -H "Content-Type: application/json" \
  -d '{"name":"Belajar Flask","id_user":1}'

# List todos
curl http://127.0.0.1:5000/todos

# Delete todo (id 3)
curl -X DELETE http://127.0.0.1:5000/todos/3
```

## Notes
- Database file is stored at `db.sqlite` in the project root.
- Change the database URL in `app.py` if you want to use a different DB engine.
- Remember to activate the virtual environment each time you work on the project.


