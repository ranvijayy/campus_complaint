# 🎓 Campus Complaint Management API

<p align="center">
  <img src="https://img.shields.io/badge/Django-Backend-092E20?style=for-the-badge&logo=django" />
  <img src="https://img.shields.io/badge/DRF-REST_API-red?style=for-the-badge&logo=django" />
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python" />
  <img src="https://img.shields.io/badge/Authentication-Token-orange?style=for-the-badge" />
</p>

<p align="center">
  A Django REST Framework based campus complaint management API.
</p>

---

## 📌 About the Project

**Campus Complaint Management API** is a backend project developed using Django and Django REST Framework.

It provides APIs for student registration, authentication, complaint submission, complaint tracking, profile management, and administrative complaint handling.

This project was developed as a practical backend learning project.

## ✨ Features

- 👨‍🎓 Student registration and authentication
- 🔐 Token-based authentication
- 📝 Submit campus complaints
- 📋 View personal complaints
- ✏️ Update and delete complaints
- 📌 Track resolved complaints
- 👤 Profile viewing and updating
- 🛡️ Admin complaint management
- 🔑 Password change functionality
- 📡 RESTful API architecture
- 🗄️ Django ORM and SQLite database
- 📂 Media file handling

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Backend framework |
| Django REST Framework | REST API development |
| SQLite | Database |
| DRF Token Authentication | API authentication |
| Git & GitHub | Version control |

## 📁 Project Structure

```text
campus_complaint/
│
├── campus_complaint/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── students/
│   ├── migrations/
│   ├── models.py
│   ├── serializer.py
│   ├── views.py
│   ├── urls.py
│   ├── signals.py
│   └── admin.py
│
├── media/
├── db.sqlite3
├── manage.py
└── .gitignore
```

## 🔌 API Endpoints

Base URL:

```text
http://127.0.0.1:8000/
```

### 🔐 Authentication

| Method | Endpoint | Access | Description |
|---|---|---|---|
| POST | `/register/` | Public | Register a new student |
| POST | `/login/` | Public | Student login and token generation |
| POST | `/logout/` | Authenticated | Logout and delete token |
| POST | `/admin-login/` | Public | Admin login and token generation |
| PUT | `/password-change/` | Authenticated | Change password and revoke token |

### 📝 Student Complaint Management

| Method | Endpoint | Access | Description |
|---|---|---|---|
| POST | `/complain/` | Authenticated | Submit a new complaint |
| GET | `/view_complain/` | Authenticated | View personal complaints |
| GET | `/view_complain/<id>/` | Authenticated | View a specific personal complaint |
| PUT | `/edit-complain/<id>/` | Authenticated | Update a complaint |
| PATCH | `/edit-complain/<id>/` | Authenticated | Partially update a complaint |
| DELETE | `/delete_complain/<id>/` | Authenticated | Delete a personal complaint |
| GET | `/resolved/` | Authenticated | View resolved complaints |

### 👤 Profile Management

| Method | Endpoint | Access | Description |
|---|---|---|---|
| GET | `/profile/` | Authenticated | View user profile |
| PUT | `/edit-profile/` | Authenticated | Update complete profile |
| PATCH | `/edit-profile/` | Authenticated | Partially update profile |

### 🛡️ Admin Complaint Management

| Method | Endpoint | Access | Description |
|---|---|---|---|
| GET | `/admin-complain/` | Admin | View all complaints |
| PUT | `/admin-edit-complain/<id>/` | Admin | Update complete complaint details |
| PATCH | `/admin-edit-complain/<id>/` | Admin | Partially update complaint details |
| GET | `/admin-complain-pending/` | Authenticated | View pending complaints |

### 🖥️ Django Admin

| Method | Endpoint | Description |
|---|---|---|
| GET | `/admin/` | Django administration panel |

## 🔑 Authentication

The project uses Django REST Framework Token Authentication.

After login, the API returns an authentication token.

Include the token in the request header for protected endpoints:

```http
Authorization: Token YOUR_TOKEN
```

## 🧪 API Testing

The API can be tested using:

- Postman
- Thunder Client
- cURL

Test registration, login, complaint operations, profile updates, and protected endpoints.

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/ranvijayy/campus_complaint.git
```

### 2. Navigate to the project

```bash
cd campus_complaint
```

### 3. Create a virtual environment

```bash
python3 -m venv venv
```

### 4. Activate the environment

**macOS / Linux**

```bash
source venv/bin/activate
```

**Windows**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install django djangorestframework
```

### 6. Apply migrations

```bash
python manage.py migrate
```

### 7. Run the server

```bash
python manage.py runserver
```

The API will be available at:

```text
http://127.0.0.1:8000/
```

## 🎯 Learning Objectives

- Building REST APIs with Django REST Framework
- Working with serializers and models
- Implementing token authentication
- Using authentication and permission classes
- Handling HTTP methods and status codes
- Managing database relationships
- Implementing user-specific data access
- Using Git and GitHub for version control

## 🔮 Future Improvements

- Add API documentation with Swagger
- Implement automated API tests
- Improve role-based permissions
- Add complaint status tracking
- Deploy the API to a cloud platform

---

## 👨‍💻 Author

**Ranvijay Singh Sisodiya**

BCA Student | Backend Developer

GitHub: [@ranvijayy](https://github.com/ranvijayy)

