# CloudPulse Lite — Backend Health Monitoring Platform

A backend REST API built with **Python, FastAPI, PostgreSQL, and Docker** that allows users to register, authenticate, and manage a list of services they want to monitor.

---

## Features

- User registration and login with JWT authentication
- Secure password hashing with bcrypt
- Create, read, update, and delete monitored services
- Each user can only access their own services
- `/health` endpoint for uptime checks
- `/metrics` endpoint with request count, uptime, and status
- Structured logging on all key actions
- Dockerized with docker-compose
- Full test suite with pytest

---

## Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.11 |
| Framework | FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Auth | JWT (python-jose) + bcrypt (passlib) |
| Validation | Pydantic v2 |
| Containerization | Docker + Docker Compose |
| Testing | pytest + httpx |

---

## Folder Structure

```
cloudpulse-lite/
├── app/
│   ├── main.py               # App entry point, middleware, route registration
│   ├── config/
│   │   └── settings.py       # Environment variable configuration
│   ├── database/
│   │   └── connection.py     # SQLAlchemy engine and session
│   ├── models/
│   │   ├── user.py           # User database model
│   │   └── service.py        # MonitoredService database model
│   ├── schemas/
│   │   ├── user.py           # Pydantic schemas for users
│   │   └── service.py        # Pydantic schemas for services
│   ├── auth/
│   │   ├── jwt_handler.py    # JWT create and verify
│   │   └── dependencies.py   # get_current_user dependency
│   ├── routes/
│   │   ├── auth.py           # /auth/register and /auth/login
│   │   ├── services.py       # CRUD routes for monitored services
│   │   └── health.py         # /health and /metrics
│   └── utils/
│       ├── password.py       # bcrypt hash and verify
│       ├── logger.py         # Structured logger
│       └── metrics.py        # In-memory request counter and uptime
├── tests/
│   ├── conftest.py           # Test client and fixtures
│   ├── test_auth.py          # Auth route tests
│   ├── test_services.py      # Services route tests
│   └── test_health.py        # Health and metrics tests
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## API Endpoints

### Authentication
| Method | Endpoint | Description | Auth Required |
|---|---|---|---|
| POST | `/auth/register` | Register a new user | No |
| POST | `/auth/login` | Login and get JWT token | No |

### Monitored Services
| Method | Endpoint | Description | Auth Required |
|---|---|---|---|
| POST | `/services/` | Create a new service | Yes |
| GET | `/services/` | List all your services | Yes |
| GET | `/services/{id}` | Get a specific service | Yes |
| PUT | `/services/{id}` | Update a service | Yes |
| DELETE | `/services/{id}` | Delete a service | Yes |

### Health & Metrics
| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | App health status |
| GET | `/metrics` | Request count, uptime, status |
| GET | `/` | Welcome message |

---

## Database Schema

### users
| Column | Type | Description |
|---|---|---|
| id | Integer (PK) | Auto-increment primary key |
| username | String(50) | Unique username |
| email | String(100) | Unique email address |
| hashed_password | String(255) | bcrypt hashed password |
| is_active | Boolean | Account active status |
| created_at | DateTime | Registration timestamp |

### monitored_services
| Column | Type | Description |
|---|---|---|
| id | Integer (PK) | Auto-increment primary key |
| name | String(100) | Service display name |
| url | String(255) | Service URL |
| description | String(500) | Optional description |
| is_active | Boolean | Monitoring active status |
| owner_id | Integer (FK) | References users.id |
| created_at | DateTime | Creation timestamp |
| updated_at | DateTime | Last update timestamp |

---

## Setup Instructions

### Option 1: Run with Docker Compose (Recommended)

```bash
# Clone the repo
git clone https://github.com/TheJackHacker143/cloudpulse-lite.git
cd cloudpulse-lite

# Copy env file
cp .env.example .env

# Edit .env and set your SECRET_KEY
# SECRET_KEY=your-very-secret-key-change-this

# Start everything
docker-compose up --build

# App runs at http://localhost:8000
# API docs at http://localhost:8000/docs
```

### Option 2: Run Locally

**Prerequisites:** Python 3.11+, PostgreSQL running locally

```bash
# Clone and enter project
git clone https://github.com/TheJackHacker143/cloudpulse-lite.git
cd cloudpulse-lite

# Create virtual environment
python -m venv venv
source venv/bin/activate        # Linux/Mac
venv\Scripts\activate           # Windows

# Install dependencies
pip install -r requirements.txt

# Create PostgreSQL database
psql -U postgres -c "CREATE DATABASE cloudpulse;"

# Configure .env
cp .env.example .env
# Edit .env:
# DATABASE_URL=postgresql://postgres:yourpassword@localhost:5432/cloudpulse
# SECRET_KEY=your-very-secret-key

# Run the app
uvicorn app.main:app --reload
```

---

## .env Setup

```env
DATABASE_URL=postgresql://postgres:yourpassword@localhost:5432/cloudpulse
SECRET_KEY=your-very-secret-key-change-this-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
APP_ENV=development
```

---

## Example API Requests

### Register
```bash
curl -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username": "jagannath", "email": "jagan@example.com", "password": "mypassword"}'
```

### Login
```bash
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username": "jagannath", "password": "mypassword"}'
```

### Create Service (with token)
```bash
curl -X POST http://localhost:8000/services/ \
  -H "Authorization: Bearer YOUR_TOKEN_HERE" \
  -H "Content-Type: application/json" \
  -d '{"name": "My API", "url": "https://api.example.com", "description": "Main API"}'
```

### List Services
```bash
curl http://localhost:8000/services/ \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

### Health Check
```bash
curl http://localhost:8000/health
```

### Metrics
```bash
curl http://localhost:8000/metrics
```

---

## Running Tests

```bash
# Install dependencies if not done
pip install -r requirements.txt

# Run all tests
pytest tests/ -v

# Run specific test file
pytest tests/test_auth.py -v
```

Tests use SQLite in-memory database — no PostgreSQL needed for testing.

---

## GitHub Commit History

| # | Commit Message | Files |
|---|---|---|
| 1 | `init: setup FastAPI project structure and folder layout` | All folders, `__init__.py` files, `.gitignore` |
| 2 | `config: add environment variable settings with pydantic-settings` | `app/config/settings.py`, `.env.example`, `requirements.txt` |
| 3 | `db: add PostgreSQL connection, SQLAlchemy engine, and session` | `app/database/connection.py` |
| 4 | `models: add User and MonitoredService database models` | `app/models/user.py`, `app/models/service.py` |
| 5 | `schemas: add Pydantic schemas for request/response validation` | `app/schemas/user.py`, `app/schemas/service.py` |
| 6 | `auth: implement JWT token generation, verification, and password hashing` | `app/auth/jwt_handler.py`, `app/auth/dependencies.py`, `app/utils/password.py` |
| 7 | `routes: add user registration and login APIs` | `app/routes/auth.py` |
| 8 | `routes: add CRUD APIs for monitored services with JWT protection` | `app/routes/services.py` |
| 9 | `observability: add structured logging, /health and /metrics endpoints` | `app/utils/logger.py`, `app/utils/metrics.py`, `app/routes/health.py` |
| 10 | `app: wire up main.py with all routes and request counter middleware` | `app/main.py` |
| 11 | `docker: add Dockerfile and docker-compose with PostgreSQL service` | `Dockerfile`, `docker-compose.yml` |
| 12 | `tests: add pytest test suite for auth, services, and health routes` | `tests/conftest.py`, `tests/test_*.py` |
