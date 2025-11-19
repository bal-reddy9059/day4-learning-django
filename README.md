# Django Todo API (Token Authentication)

This is a simple Todo API built using Django REST Framework.  
Each user can sign up, log in, receive a token, and manage only their own todos.

The API uses Token Authentication, and each todo is linked to the logged-in user.

## Features

- User signup (returns token)
- User login (returns token)
- Token-based authentication
- CRUD API for todos
- Each user sees only their own todos
- Owner is automatically set when creating a todo

## Installation

### 1. Clone the repository
git clone https://github.com/your-username/todo-api.git
cd todo-api

### 2. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate       (Windows)
source venv/bin/activate   (Mac/Linux)

### 3. Install dependencies
pip install -r requirements.txt

### 4. Run migrations
python manage.py migrate

### 5. Start the server
python manage.py runserver

## API Endpoints

### Signup
POST /api/auth/signup/

### Login
POST /api/auth/login/

Send username and password in JSON body.

### Todos (Authenticated)
GET /api/todos/
POST /api/todos/
PUT /api/todos/<id>/
DELETE /api/todos/<id>/

Send token in headers:
Authorization: Token your_token_here

## Project Structure

project/
│── manage.py
│── project/
│    ├── settings.py
│    ├── urls.py
└── todo/
     ├── models.py
     ├── serializers.py
     ├── views.py
     ├── auth_views.py
     ├── urls.py

"# day4-learning-django" 
