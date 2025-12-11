# Task Management System (Django REST API)

A complete and production-ready **Task Management REST API** built using:

- **Django 5+**
- **Django REST Framework**
- **SimpleJWT Authentication**
- **SQLite Database**
- **RBAC (Admin/User roles)**
- **Full CRUD operations**
- **Search, Filter, Sorting, Pagination**



---

## 🛠️ Installation & Environment Setup

### 1. Create Virtual Environment

```bash
python -m venv venv
```

### 2. Activate Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux/macOS:**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🚀 Running the Project

### Apply Migrations

```bash
python manage.py migrate
```

### (Optional) Create Admin User

```bash
python manage.py createsuperuser
```

### Start Server

```bash
python manage.py runserver
```

Server URL:

👉 [**http://127.0.0.1:8000/**](http://127.0.0.1:8000/)

---

## 🔐 Authentication Guide (JWT)

### Register User

**POST** `/api/auth/register/`

```json
{
  "username": "testuser",
  "password": "123456",
  "email": "test@example.com"
}
```

### Login (Receive Access + Refresh Tokens)

**POST** `/api/auth/login/`

```json
{
  "username": "testuser",
  "password": "123456"
}
```

### Refresh Token

**POST** `/api/auth/refresh/`

```json
{
  "refresh": "<refresh_token>"
}
```

### Add Authorization Header

```
Authorization: Bearer <access_token>
```

---

## 👤 Roles & Permissions (RBAC)

### Normal User

- Create tasks
- View only their own tasks
- Update/Delete only their own tasks

### Admin User

- View all tasks
- Update/Delete any task
- Filter tasks by owner:
  ```
  /api/tasks/?owner=username
  ```

### Assign Admin Role

1. Start server
2. Visit: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)
3. Open a user profile
4. Enable **Staff status**
5. Save

---

## 📚 API Endpoints Summary

### 🔐 Authentication Endpoints

| Method | Endpoint              | Description          |
| ------ | --------------------- | -------------------- |
| POST   | `/api/auth/register/` | Register new user    |
| POST   | `/api/auth/login/`    | Obtain JWT tokens    |
| POST   | `/api/auth/refresh/`  | Refresh access token |

---

### 📝 Task Endpoints

| Method | Endpoint           | Description                                      |
| ------ | ------------------ | ------------------------------------------------ |
| GET    | `/api/tasks/`      | List tasks (user = own tasks, admin = all tasks) |
| POST   | `/api/tasks/`      | Create task                                      |
| GET    | `/api/tasks/<id>/` | Retrieve task                                    |
| PUT    | `/api/tasks/<id>/` | Update task                                      |
| DELETE | `/api/tasks/<id>/` | Delete task                                      |

---

## 🔍 Search, Filter, Sorting, Pagination

### Search

Search in title & description:

```
/api/tasks/?search=keyword
```

### Sorting

```
/api/tasks/?ordering=title
/api/tasks/?ordering=created_at
/api/tasks/?ordering=due_date
```

Descending:

```
/api/tasks/?ordering=-created_at
```

### Filters

**Status:**

```
/api/tasks/?status=true
/api/tasks/?status=false
```

**Owner (Admin only):**

```
/api/tasks/?owner=username
```

### Pagination

Default: **10 tasks per page**

---

## 🧪 Running Tests

```bash
python manage.py test
```



---

## 🐳 Docker Usage

Run using Docker:

```bash
docker-compose up --build
```

This will automatically:

- Build the image
- Install dependencies
- Apply migrations
- Start server on port 8000

---

##

