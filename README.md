# 💰 Finance Management Backend (Django)

A robust Django-based backend system for managing financial records with role-based access control, validation, and structured data handling.

---

## 🔐 Demo Credentials (For Local Testing)

### Admin User

* **Username**: `admin`
* **Password**: `admin123`
* **Access**: Full control (users, roles, records)

### Analyst User

* **Username**: `analyst`
* **Password**: `analyst123`
* **Access**: Create & manage own records, view analytics

### Viewer User

* **Username**: `viewer`
* **Password**: `viewer123`
* **Access**: Read-only access

---

## 📋 Table of Contents

1. Overview
2. Features
3. Tech Stack
4. Project Structure
5. Setup Instructions
6. Models Overview
7. Access Control
8. Validation Rules
9. Future Enhancements

---

## 🎯 Overview

This project is a backend system designed to manage financial transactions such as income and expenses.

It includes:

* Custom user authentication
* Role-based permissions
* Financial record tracking
* Data validation and integrity
* Scalable backend architecture

---

## ✨ Features

### 👥 User & Role Management

* ✅ Custom User Model
* ✅ Role-based system (Viewer, Analyst, Admin)
* ✅ User-specific data access

### 💰 Financial Records

* ✅ Add income & expense records
* ✅ Categories (salary, food, transport, etc.)
* ✅ UUID-based unique IDs
* ✅ Soft delete support

### ⚙️ Backend Logic

* ✅ Data validation (amount, date)
* ✅ Clean ORM design
* ✅ Optimized queries with indexing

---

## 🛠️ Tech Stack

| Component      | Technology        |
| -------------- | ----------------- |
| Backend        | Django            |
| Language       | Python            |
| Database       | SQLite            |
| ORM            | Django ORM        |
| Authentication | Custom User Model |

---

## 📁 Project Structure

```
Zrovyn_Assessment/
│
├── users/                  # Custom user model
│   ├── models.py
│
├── finance_records/        # Financial records app
│   ├── models.py
│
├── manage.py
├── db.sqlite3
└── requirements.txt
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone Repository

```bash
git clone <your-repo-link>
cd Zrovyn_Assessment
```

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5️⃣ Create Superuser

```bash
python manage.py createsuperuser
```

### 6️⃣ Run Server

```bash
python manage.py runserver
```

Server will run at:
👉 http://127.0.0.1:8000/

---

## 🔑 Important Configuration

In `settings.py`, ensure:

```python
AUTH_USER_MODEL = 'users.CustomUser'
```

---

## 📌 Models Overview

### 👤 CustomUser

* Extends Django's AbstractUser
* Used for authentication

### 🎭 Role

* Viewer → Read-only
* Analyst → Create & analyze
* Admin → Full access

### 💵 FinancialRecord

* Tracks income & expenses
* Fields:

  * amount
  * record_type
  * category
  * date
  * description
* Linked to user using ForeignKey

---

## 🔐 Access Control

| Action         | Viewer | Analyst  | Admin |
| -------------- | ------ | -------- | ----- |
| View Records   | ✅      | ✅        | ✅     |
| Create Records | ❌      | ✅        | ✅     |
| Edit Records   | ❌      | Own Only | All   |
| Delete Records | ❌      | ❌        | ✅     |

---

## ✅ Validation Rules

* Amount must be greater than 0
* Date cannot be in the future

---

## 🚀 Future Enhancements

* Django REST Framework APIs
* JWT Authentication
* Dashboard analytics
* Deployment (AWS / GCP / Render)
* Frontend Integration (React)

---

## 👩‍💻 Author

**Vagisha Kumari**

* B.Tech IT Graduate
* Backend Developer (Django, Java, Python)
* Strong in Data Structures & Problem Solving

---

## 🌟 Project Highlights

* Custom Authentication System
* Clean Django Architecture
* Real-world Financial Use Case
* Backend-focused Implementation

---

## 🎯 Conclusion

This project demonstrates strong backend development skills including:

* Django ORM mastery
* Custom user handling
* Role-based access logic
* Data validation & clean architecture

---