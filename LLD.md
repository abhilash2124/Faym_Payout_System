# Low Level Design (LLD)

## Project Overview

The Faym Payout System is a backend application developed using FastAPI, SQLAlchemy, and SQLite. It manages affiliate sales, advance payouts, final payouts, wallet balances, withdrawals, and failed withdrawal recovery.

---

# Database Design

## User

| Field | Type |
|--------|------|
| id | Integer |
| name | String |
| withdrawable_balance | Float |
| created_at | DateTime |

---

## Brand

| Field | Type |
|--------|------|
| id | Integer |
| name | String |
| created_at | DateTime |

---

## Sale

| Field | Type |
|--------|------|
| id | Integer |
| user_id | FK |
| brand_id | FK |
| earning | Float |
| status | Pending / Approved / Rejected |
| advance_paid | Boolean |
| created_at | DateTime |

---

## Payout

| Field | Type |
|--------|------|
| id | Integer |
| sale_id | FK |
| user_id | FK |
| payout_type | ADVANCE / FINAL |
| amount | Float |
| status | SUCCESS |
| created_at | DateTime |

---

## Withdrawal

| Field | Type |
|--------|------|
| id | Integer |
| user_id | FK |
| amount | Float |
| status | SUCCESS / FAILED |
| created_at | DateTime |

---

# Entity Relationships

```text
User
 │
 ├── Sale
 │      │
 │      └── Payout
 │
 └── Withdrawal

Brand
 │
 └── Sale
```

---

# API Design

| Method | Endpoint | Purpose |
|---------|----------|---------|
| POST | /sales | Create Sale |
| GET | /sales | View Sales |
| POST | /advance-payout | Process 10% Advance Payout |
| PATCH | /sales/{id} | Approve / Reject Sale |
| POST | /withdraw | Withdraw Money |
| GET | /withdrawals | View Withdrawals |
| PATCH | /withdrawals/{id}/fail | Failed Withdrawal Recovery |

---

# Business Workflow

```text
Create Sale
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
Wallet Balance Updated
      │
      ▼
Withdrawal Request
      │
      ▼
Success / Failed
      │
      ▼
Recovery (If Failed)
```

---

# Design Decisions

- FastAPI is used to build REST APIs.
- SQLAlchemy is used as the ORM.
- SQLite is used as the database for simplicity.
- Pydantic validates API requests.
- Separate Payout and Withdrawal tables are maintained for better auditability.
- Wallet balance is stored in the User table for efficient retrieval.

---

# Assumptions

- One user and one brand are seeded during application startup.
- Advance payout is 10% of sale earnings.
- Final payout is the remaining 90%.
- Only one withdrawal is allowed every 24 hours.
- Failed withdrawals credit the amount back to the user's wallet.

---

# Future Improvements

- JWT Authentication
- Role-based Access Control
- Background Scheduler for Advance Payout
- PostgreSQL Support
- Docker Deployment
- Unit Testing
- CI/CD Pipeline