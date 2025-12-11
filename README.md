# Task Management System (Django REST API)

## Overview
This project implements a Task Management REST API with:
- Django 5+ (compatible)
- Django REST Framework
- SimpleJWT authentication (access + refresh)
- SQLite database

## Installation (local)
1. Create a virtualenv and install requirements:
   ```
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
2. Run migrations:
   ```
   python manage.py migrate
   python manage.py createsuperuser
   ```
3. Run server:
   ```
   python manage.py runserver
   ```

## API Endpoints
- `POST /api/auth/register/` - register new user
  payload: `{ "username","password","email" }`
- `POST /api/auth/login/` - obtain tokens
  payload: `{ "username","password" }` -> returns `{ access, refresh }`
- `POST /api/auth/refresh/` - refresh access token
- `GET /api/tasks/` - list tasks (admin sees all; normal users see their own)
- `POST /api/tasks/` - create task
- `GET /api/tasks/<id>/` - retrieve
- `PUT /api/tasks/<id>/` - update (owner or admin)
- `DELETE /api/tasks/<id>/` - delete (owner or admin)

## Features
- Search: `?search=term` (title, description)
- Ordering: `?ordering=created_at` or `?ordering=due_date` or `?ordering=title`
- Pagination: default 10 items per page
- Filter by status: `?status=true` or `?status=false`
- Filter by owner: `?owner=username` (admin only)

## Running Tests
```
python manage.py test
```

## Docker
Build and run:
```
docker-compose up --build
```


