# to-do-list-flask
A REST API for managing people and their to-do tasks, built with Flask and SQLAlchemy.

## Tech Stack
- Python
- Flask
- SQLAlchemy
- Flask-Marshmallow

## Setup

### Step 1: Install requirements
```
pip install -r requirements.txt
```

### Step 2: Initialize migrations
```
flask --app app.py db init
```

### Step 3: Run the server
```
python app.py
```

The server runs on `http://localhost:5001`.

## API Endpoints

### Persons

| Method | URL | Description |
|--------|-----|-------------|
| GET | `/person` | Get all persons |
| GET | `/person/<id>` | Get a person by ID |
| POST | `/person` | Create a person |
| PUT | `/person/<id>` | Update a person |
| DELETE | `/person/<id>` | Delete a person |

### Tasks

| Method | URL | Description |
|--------|-----|-------------|
| GET | `/person/<person_id>/task/` | Get all tasks for a person |
| GET | `/person/<person_id>/task/<task_id>` | Get a specific task |
| POST | `/person/<person_id>/task/` | Create a task for a person |
| PUT | `/person/<person_id>/task/<task_id>` | Update a task |
| DELETE | `/person/<person_id>/task/<task_id>` | Delete a task |

## Example Requests

### Create a person
```
POST /person
```
```json
{
  "name": "John",
  "email": "john@example.com"
}
```

### Create a task
```
POST /person/person_id/task/
```
```json
{
  "title": "Buy groceries",
  "description": "Milk and eggs",
  "priority": "High"
}
```

### Update a task
```
PUT /person/person_id/task/task_id
```
```json
{
  "title": "Buy groceries",
  "description": "Milk, eggs, and bread",
  "priority": "Low"
}
```
