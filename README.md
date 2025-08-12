# Task Manager API

A simple Task Manager API built with FastAPI and SQLite database for internship assignment.

## Features

- **GET /tasks** - Get all tasks
- **POST /tasks** - Create a new task
- **DELETE /tasks/{id}** - Delete a task by ID
- **PUT /tasks/{id}** - Update a task title (Bonus feature)
- **Validation** - Task titles must be at least 3 characters long
- **SQLite Database** - Simple file-based database
- **Swagger UI** - Interactive API documentation

## Quick Start

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the API
```bash
python main.py
```

### Step 3: Test with Swagger UI
Open your browser and go to: **http://127.0.0.1:8000/docs**

## API Endpoints

### 1. Get All Tasks
- **URL**: `GET /tasks`
- **Description**: Retrieve all tasks from the database

### 2. Create New Task
- **URL**: `POST /tasks`
- **Body**: 
```json
{
  "title": "Your task title here"
}
```
- **Validation**: Title must be at least 3 characters long

### 3. Delete Task
- **URL**: `DELETE /tasks/{id}`
- **Description**: Delete a task by its ID

### 4. Update Task (Bonus)
- **URL**: `PUT /tasks/{id}`
- **Body**:
```json
{
  "title": "Updated task title"
}
```
- **Validation**: Title must be at least 3 characters long

## Testing with Swagger UI

1. Start the server: `python main.py`
2. Open your browser and go to: http://127.0.0.1:8000/docs
3. Click on any endpoint to test it directly from the browser

## Project Structure

```
task-manager-api/
├── main.py              # Main FastAPI application
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## Database

- **Type**: SQLite (file-based database)
- **File**: `tasks.db` (created automatically when you first run the app)
- **Tables**: `tasks` table with columns: `id`, `title`, `completed`

## Requirements

- Python 3.7 or higher

## Submission

This project meets all internship assignment requirements:
- ✅ FastAPI with SQLite database
- ✅ GET, POST, DELETE endpoints
- ✅ PUT endpoint (bonus)
- ✅ Validation (3+ characters)
- ✅ Swagger UI testing
- ✅ Clean, simple code structure

Happy coding! 🚀 