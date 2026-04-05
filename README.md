# Finance Dashboard Backend

## Overview

This project is a backend system for a finance dashboard built using Django and Django REST Framework. It supports financial record management, role-based access control, and dashboard analytics.

---

## Features

### 1. User & Role Management

* Custom User model
* Roles: Admin, Analyst, Viewer
* Role-based access control (RBAC)

### 2. Financial Records

* Create, Read, Update, Delete (CRUD)
* Fields:

  * Amount
  * Type (Income/Expense)
  * Category
  * Date
  * Notes

### 3. Dashboard APIs

* Total Income
* Total Expense
* Net Balance
* Category-wise breakdown

### 4. Security

* Authentication required
* Role-based permissions implemented

---

## Tech Stack

* Python
* Django
* Django REST Framework
* SQLite

---

## API Endpoints

### Financial Records

* GET /api/records/
* POST /api/records/
* PUT /api/records/{id}/
* DELETE /api/records/{id}/

### Dashboard

* GET /api/dashboard/summary/

---

## Setup Instructions

1. Clone repository
2. Create virtual environment
3. Install dependencies:
   pip install django djangorestframework
4. Run migrations:
   python manage.py migrate
5. Run server:
   python manage.py runserver

---

## Notes

* Roles can be managed via Django Admin Panel
* Default authentication uses session-based login

---

## Author

Sanyam Jain
