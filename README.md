# 💰 Faym Payout System

![Python](https://img.shields.io/badge/Python-3.10-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.139-green)
![SQLite](https://img.shields.io/badge/SQLite-Database-blue)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-ORM-red)
![Pydantic](https://img.shields.io/badge/Pydantic-Validation-orange)
![License](https://img.shields.io/badge/License-MIT-green)

A backend payout management system built for the Faym Backend Assignment. The application manages affiliate sales, advance payouts, final payouts, wallet balances, withdrawals, and failed payout recovery using FastAPI, SQLAlchemy, and SQLite.

---

# 📑 Table of Contents

- Overview
- Features
- System Architecture
- Technology Stack
- Project Structure
- Setup
- API Endpoints
- Database Schema
- Business Workflow
- Design Decisions
- Future Improvements
- Author

---

# 📸 Overview

This project simulates a payout management platform where affiliates earn commission from completed sales.

The system supports:

- Sale Creation
- 10% Advance Payout
- Final Payout after Approval
- Wallet Management
- Withdrawal Processing
- Failed Withdrawal Recovery
- 24-Hour Withdrawal Validation

---

# 🚀 Features

- ✅ Create Sales
- ✅ Process 10% Advance Payout
- ✅ Prevent Duplicate Advance Payout
- ✅ Admin Approval / Rejection
- ✅ Final Payout Processing
- ✅ Wallet Balance Management
- ✅ Withdrawal Processing
- ✅ One Withdrawal Every 24 Hours
- ✅ Failed Withdrawal Recovery
- ✅ Interactive Swagger Documentation

---

# 🏗️ System Architecture

```text
Client
   │
   ▼
FastAPI API
   │
   ▼
Business Logic
   │
   ▼
SQLAlchemy ORM
   │
   ▼
SQLite Database
```

---

# 💻 Technology Stack

| Technology | Purpose |
|------------|---------|
| Python 3.10 | Backend Language |
| FastAPI | REST API Framework |
| SQLAlchemy | ORM |
| SQLite | Database |
| Pydantic | Request Validation |
| Uvicorn | ASGI Server |

---

# 📂 Project Structure

```text
faym-payout-system/
│
├── app/
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   ├── routers.py
│   ├── schemas.py
│
├── README.md
├── requirements.txt
├── .gitignore
└── test.db
```

---

# ⚙️ Setup

## Clone Repository

```bash
git clone <repository-url>

cd faym-payout-system
```

## Create Virtual Environment

```bash
python -m venv venv
```

Windows

```bash
venv\Scripts\activate
```

Linux / Mac

```bash
source venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Run Server

```bash
uvicorn app.main:app --reload
```

Open

```
http://127.0.0.1:8000/docs
```

---

# 🔌 API Endpoints

## Sales

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | /sales | Create Sale |
| GET | /sales | Get All Sales |

---

## Payout

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | /advance-payout | Process Advance Payout |
| GET | /payouts | Get Payout History |

---

## Admin

| Method | Endpoint | Description |
|---------|----------|-------------|
| PATCH | /sales/{sale_id}?status=approved | Approve Sale |
| PATCH | /sales/{sale_id}?status=rejected | Reject Sale |

---

## Withdrawal

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | /withdraw | Withdraw Money |
| GET | /withdrawals | Withdrawal History |
| PATCH | /withdrawals/{id}/fail | Failed Withdrawal Recovery |

---

# 🗄️ Database Schema

## Users

| Column | Type |
|---------|------|
| id | Integer |
| name | String |
| withdrawable_balance | Float |
| created_at | DateTime |

---

## Brands

| Column | Type |
|---------|------|
| id | Integer |
| name | String |

---

## Sales

| Column | Type |
|---------|------|
| id | Integer |
| user_id | FK |
| brand_id | FK |
| earning | Float |
| status | Pending / Approved / Rejected |
| advance_paid | Boolean |

---

## Payouts

| Column | Type |
|---------|------|
| id | Integer |
| sale_id | FK |
| user_id | FK |
| payout_type | ADVANCE / FINAL |
| amount | Float |
| status | SUCCESS |

---

## Withdrawals

| Column | Type |
|---------|------|
| id | Integer |
| user_id | FK |
| amount | Float |
| status | SUCCESS / FAILED |
| created_at | DateTime |

---

# 🔄 Business Workflow

```text
Sale Created
      │
      ▼
Pending Sale
      │
      ▼
Advance Payout (10%)
      │
      ▼
Admin Approval
      │
      ▼
Final Payout (90%)
      │
      ▼
Wallet Updated
      │
      ▼
Withdrawal
      │
      ▼
Success / Failed
      │
      ▼
Recovery (if failed)
```

---

# 🎨 Design Decisions

- FastAPI chosen for lightweight REST API development.
- SQLAlchemy used for ORM-based database interaction.
- SQLite selected for quick local setup and assignment simplicity.
- Pydantic used for request validation.
- Separate tables for Sales, Payouts, and Withdrawals improve auditability.
- Wallet balance maintained in the User table for efficient balance retrieval.

---

# 🗺️ Future Improvements

- JWT Authentication
- Role-based Admin Access
- Payment Gateway Integration
- Background Scheduler for Advance Payouts
- Docker Support
- PostgreSQL Migration
- Unit Testing
- CI/CD Pipeline

---

# 📌 Project Summary

This project demonstrates the design and implementation of a payout management backend using FastAPI. It handles the complete affiliate payout lifecycle including sales tracking, advance payouts, final payouts, wallet management, withdrawals, duplicate payout prevention, and failed withdrawal recovery.

---

# 👨‍💻 Author

**Abhilash Addagatla**