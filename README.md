# Finance Dashboard Backend

## Overview

This project implements a **backend system for a finance dashboard** that manages users, financial records, and aggregated analytics.
The system is designed to demonstrate **backend architecture, API design, database modeling, validation, and role-based access logic**.

The backend exposes REST APIs that allow a frontend dashboard to retrieve financial insights such as total income, expenses, category breakdown, and monthly trends.

---

# Tech Stack

* **FastAPI** – Web framework for building APIs
* **SQLAlchemy** – ORM for database interactions
* **SQLite** – Lightweight relational database
* **Pydantic** – Data validation
* **Uvicorn** – ASGI server

---

# Project Features

## 1. User Management

The system supports managing users and assigning roles.

Roles supported:

* **Viewer**

  * Can view dashboard data
* **Analyst**

  * Can view records and analytics
* **Admin**

  * Can create, update, and delete records and users

APIs:

POST /users
GET /users
DELETE /users/{user_id}

---

## 2. Financial Records Management

Each financial record includes:

* Amount
* Type (income / expense)
* Category
* Date
* Notes

Supported operations:

POST /records
GET /records
PUT /records/{record_id}
DELETE /records/{record_id}

Filtering is also supported:

GET /records?type=expense
GET /records?category=food
GET /records?date=2026-04-02

---

## 3. Dashboard Analytics APIs

The backend provides aggregated financial insights for dashboards.

Available analytics endpoints:

GET /dashboard/summary
Returns total income, total expenses, and net balance.

GET /dashboard/category-summary
Returns expense totals grouped by category.

GET /dashboard/monthly-trends
Returns financial trends grouped by month.

GET /dashboard/recent-records
Returns the most recent financial transactions.

Example response:

{
"total_income": 50000,
"total_expense": 12000,
"net_balance": 38000
}

---

# Project Structure

finance-dashboard-backend/
│
├── app/
│   ├── routes/
│   │   ├── users.py
│   │   ├── records.py
│   │   └── dashboard.py
│   │
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── main.py
│
├── finance.db
├── requirements.txt
└── README.md


---

# Database

The application uses **SQLite** for data persistence.

Tables used:

### Users

* id
* name
* email
* role
* status

### Financial Records

* id
* amount
* type
* category
* date
* notes

The database file (`finance.db`) is automatically created when the application runs.

---

# Setup Instructions

### 1. Clone the repository

git clone <https://github.com/Manoj-0606/finance-dashboard-backend.git>

cd finance-dashboard-backend

---

### 2. Create virtual environment

python -m venv .venv

---

### 3. Activate environment

Windows:

.venv\Scripts\activate

Mac/Linux:

source .venv/bin/activate

---

### 4. Install dependencies

pip install -r requirements.txt

---

### 5. Run the server

uvicorn app.main:app --reload

---

### 6. Open API documentation

Swagger UI:

http://127.0.0.1:8000/docs

---

# Validation and Error Handling

The application uses **Pydantic schemas** to validate incoming data.

Examples:

* Amount must be greater than zero
* Transaction type must be either **income** or **expense**
* Role values must match allowed roles

FastAPI automatically returns structured validation errors when input is invalid.

---

# Assumptions

* SQLite is used for simplicity and local development.
* Authentication is not implemented as it was optional in the assignment.
* Role-based access control is demonstrated using role checks.

---

# Possible Future Enhancements

* JWT authentication
* Pagination for records
* Search functionality
* Soft delete for records
* Unit testing
* Docker deployment

---
## 🤖 AI Tools Usage

### Tools Used

* ChatGPT (Primary)

---

### How AI Tools Helped

I used ChatGPT throughout the development process to improve productivity and accelerate implementation. Specifically:

* Generated initial UI components for the portfolio pages
* Assisted in building the blog system (list view and detail page)
* Helped implement admin portal features such as login and blog CRUD operations
* Provided guidance for managing state using localStorage
* Helped debug issues and improve code structure

---

### Code Contribution Breakdown

* AI-assisted code: ~60–70%
* Manually written and modified code: ~30–40%

Most AI-generated code was reviewed, customized, and integrated into the project to meet specific requirements.

---

### Understanding of AI-Generated Code

I ensured that I fully understood all AI-generated code before using it. I reviewed, modified, and tested each component to ensure:

* Correct functionality
* Clean structure
* Alignment with project requirements

I am confident in explaining and extending every part of the implementation.

---

### Summary

AI tools were used as a development assistant to speed up coding and problem-solving, while all final decisions, structure, and customization were handled manually.


# Conclusion

This backend system demonstrates:

* Clean API architecture
* Financial record management
* Dashboard analytics APIs
* Role-based logic
* Data validation
* Database persistence

The APIs are designed to support a **frontend finance dashboard** that displays financial insights and transaction data.
