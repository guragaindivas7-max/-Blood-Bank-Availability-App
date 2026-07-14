# 🩸 Blood Bank Availability App

## Description

The **Blood Bank Availability App** is a web-based application developed using the **Django Framework** to help users quickly locate blood banks and check the availability of different blood groups. The system enables users to search for blood stock, register as blood donors, submit blood requests, and view blood bank information through a simple and responsive interface.

The application aims to improve access to blood during emergencies by providing an organized platform for managing blood banks, donors, blood inventory, and blood requests.

---

# ✨ Features

- User Registration and Login
- Secure User Authentication
- View Blood Bank List
- View Blood Bank Details
- Search Blood Availability by Blood Group
- Search Blood Availability by City
- Blood Stock Management
- Register as a Blood Donor
- Search Donors by Blood Group and City
- Submit Blood Requests
- Dashboard with Statistics
- Blood Availability Chart using Chart.js
- Responsive User Interface using Bootstrap 5

---

# 🛠 Technology Stack

| Category | Technology |
|----------|------------|
| Programming Language | Python 3 |
| Framework | Django |
| Database | SQLite3 |
| Frontend | HTML5, CSS3 |
| CSS Framework | Bootstrap 5 |
| JavaScript | JavaScript |
| Charts | Chart.js |
| IDE | Visual Studio Code |
| Version Control | Git & GitHub |

---

# 📁 Project Structure

```
BloodBankApp/
│
├── bank/
│   ├── migrations/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   ├── views.py
│   └── apps.py
│
├── bloodbank/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── static/
│   ├── css/
│   ├── images/
│   └── js/
│
├── templates/
│   ├── base.html
│   ├── home.html
│   ├── dashboard.html
│   ├── bloodbanks.html
│   ├── bloodbank_detail.html
│   ├── request_blood.html
│   ├── donate.html
│   ├── donors.html
│   ├── login.html
│   └── register.html
│
├── db.sqlite3
├── manage.py
├── requirements.txt
└── README.md
```

---

# 💻 Requirements

Before running the project, ensure the following software is installed:

- Python 3.10 or later
- Django
- SQLite3 (included with Python)
- Visual Studio Code (recommended)
- Git (optional)

---

# 🚀 Setup Instructions

## 1. Clone the Repository

```bash
git clone <repository-url>
```

Or download the project as a ZIP file.

---

## 2. Navigate to the Project Directory

```bash
cd BloodBankApp
```

---

## 3. Create a Virtual Environment

```bash
python -m venv env
```

---

## 4. Activate the Virtual Environment

### Windows

```bash
env\Scripts\activate
```

### Linux / macOS

```bash
source env/bin/activate
```

---

## 5. Install Dependencies

```bash
pip install -r requirements.txt
```

If `requirements.txt` is unavailable:

```bash
pip install django
```

---

## 6. Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

## 7. Create a Superuser (Optional)

```bash
python manage.py createsuperuser
```

Follow the prompts to create an administrator account.

---

## 8. Run the Development Server

```bash
python manage.py runserver
```

Open your browser and visit:

```
http://127.0.0.1:8000/
```

Admin Panel:

```
http://127.0.0.1:8000/admin/
```

---

# 👨‍💻 Author

**Name:** DOPE

**Project:** Blood Bank Availability App



