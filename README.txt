D# Django Tennis Club Management System

## 📌 Project Overview

This project is a web-based application developed using Django. It allows users to manage members of a tennis club, including viewing member lists and detailed information for each member.

The application demonstrates core Django concepts such as models, views, templates, URL routing, and database integration.

---

## 🚀 Features

* View all tennis club members
* View individual member details
* Admin panel for managing members
* Dynamic data rendering using Django templates

---

## 🛠️ Technologies Used

* Python 3
* Django 5
* SQLite (default database)
* HTML (Django Templates)

---

## ⚙️ Setup Instructions

### 1. Clone or Extract Project

Download or extract the project zip file.

### 2. Navigate to Project Folder

```bash
cd my_tennis_club
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply Database Migrations

```bash
python manage.py migrate
```

### 5. Run Development Server

```bash
python manage.py runserver
```

### 6. Open in Browser

Go to:

```
http://127.0.0.1:8000/members/
```

---

## 🔐 Admin Access (Optional)

To access the Django admin panel:

```bash
python manage.py createsuperuser
```

Then visit:

```
http://127.0.0.1:8000/admin/
```

Use the admin panel to add, update, or delete members.

---

## 📁 Project Structure

```
my_tennis_club/
├── manage.py
├── requirements.txt
├── README.txt
├── members/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── templates/
│   └── migrations/
└── my_tennis_club/
    ├── settings.py
    ├── urls.py
    └── ...
```

---

## 🧪 Testing the Application

* Navigate to `/members/` to view all members
* Click on a member name to view details
* Use admin panel to add new members

---

## ⚠️ Notes

* The SQLite database file is not included; migrations will recreate the database.
* Ensure Python and pip are installed before running the project.

---

## 👤 Author

Padmaja Rani Kambala

---

## 📄 License

This project is developed for educational purposes.

🚀 Features
View all tennis club members
View individual member details
Admin panel for managing members
Dynamic data rendering using Django templates

🛠️ Technologies Used
Python 3
Django 5
SQLite (default database)
HTML (Django Templates)

⚙️ Setup Instructions
1. Clone or Extract Project

Download or extract the project zip file.

2. Navigate to Project Folder
cd my_tennis_club
3. Install Dependencies
pip install -r requirements.txt
4. Apply Database Migrations
python manage.py migrate
5. Run Development Server
python manage.py runserver
6. Open in Browser

Go to:

http://127.0.0.1:8000/members/

🔐 Admin Access (Optional)

To access the Django admin panel:

python manage.py createsuperuser

Then visit:

http://127.0.0.1:8000/admin/

Use the admin panel to add, update, or delete members.
📁 Project Structure
my_tennis_club/
├── manage.py
├── requirements.txt
├── README.txt
├── members/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── templates/
│   └── migrations/
└── my_tennis_club/
    ├── settings.py
    ├── urls.py
    └── ...

🧪 Testing the Application
Navigate to /members/ to view all members
Click on a member name to view details
Use admin panel to add new membe

⚠️ Notes
The SQLite database file is not included; migrations will recreate the database.
Ensure Python and pip are installed before running the project

👤 Author
Padmaja Rani Kambala

📄 License
This project is developed for educational purposes.