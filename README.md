# Mattilda Backend API

A comprehensive backend API for managing schools, students, and invoices. Built with FastAPI, PostgreSQL, and Docker.

## 📋 Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [API Documentation](#api-documentation)
- [Authentication](#authentication)
- [Pagination](#pagination)
- [Database Migrations](#database-migrations)
- [Testing](#testing)
- [Logging](#logging)
- [Datadog Integration](#datadog-integration)
- [Environment Variables](#environment-variables)
- [Development](#development)
- [Troubleshooting](#troubleshooting)

## ✨ Features

- **CRUD Operations** for Schools, Students, and Invoices
- **Account Status** endpoints for Schools and Students with payment tracking
- **JWT Authentication** with user registration and login
- **Database Migrations** with Alembic
- **Comprehensive Tests** (unit and integration)
- **Auto-generated API Documentation** (OpenAPI/Swagger)
- **Health Check** endpoint
- **Pagination** support for all list endpoints (page-based and offset-based)
- **File-based Logging** with automatic rotation every 15 minutes
- **Datadog Integration** (mocks included, ready for production setup)
- **Payment Tracking** with invoice status management

## 🛠 Tech Stack

- **Python 3.11** - Programming language
- **FastAPI** - Modern, fast web framework
- **SQLAlchemy 2.0** - ORM for database operations
- **PostgreSQL 15** - Relational database
- **Alembic** - Database migrations
- **Docker & Docker Compose** - Containerization
- **Pytest** - Testing framework
- **JWT** - Authentication tokens
- **Bcrypt** - Password hashing

## 📁 Project Structure

```
matilda/
├── app/
│   ├── __init__.py
│   ├── main.py                    # FastAPI application entry point
│   ├── config.py                  # Configuration settings
│   ├── database.py                # Database connection and session management
│   ├── models.py                  # SQLAlchemy database models
│   ├── schemas.py                 # Pydantic schemas for validation
│   ├── schemas_auth.py            # Authentication schemas
│   ├── crud.py                    # CRUD operations
│   ├── auth.py                    # JWT authentication utilities
│   ├── pagination.py              # Pagination utilities
│   ├── logging_config.py          # Logging configuration
│   ├── datadog.py                 # Datadog integration (with mocks)
│   ├── datadog_examples.py        # Datadog integration examples
│   ├── routers/                   # API route handlers
│   │   ├── schools.py            # School endpoints
│   │   ├── students.py           # Student endpoints
│   │   ├── invoices.py           # Invoice endpoints
│   │   ├── account_status.py     # Account status endpoints
│   │   └── auth.py               # Authentication endpoints
│   └── middleware/                # Custom middleware
│       └── datadog_middleware.py # Datadog request tracking
├── alembic/                       # Database migrations
│   ├── env.py
│   ├── script.py.mako
│   └── versions/                 # Migration files
├── scripts/
│   └── load_sample_data.py       # Sample data loader
├── tests/                         # Test suite
│   ├── conftest.py               # Pytest configuration
│   ├── test_schools.py
│   ├── test_students.py
│   ├── test_invoices.py
│   └── test_account_status.py
├── logs/                          # Application logs (auto-generated)
├── docker-compose.yml             # Docker Compose configuration
├── Dockerfile                     # Backend Docker image
├── requirements.txt               # Python dependencies
├── pytest.ini                     # Pytest configuration
└── README.md                      # This file
```

## 🚀 Getting Started

### Prerequisites

- **Docker** and **Docker Compose** installed
- **Python 3.11+** (for local development without Docker)

### Quick Start

1. **Clone the repository** (if applicable) or navigate to the project directory

2. **Start the services:**

```bash
docker-compose up -d
```

This will:
- Start PostgreSQL database container
- Start FastAPI backend container
- Create database tables automatically
- Initialize logging system

3. **Verify the services are running:**

```bash
docker-compose ps
```

4. **Access the API:**

- **API Base URL**: `http://localhost:8000`
- **Interactive API Documentation (Swagger UI)**: `http://localhost:8000/docs`
- **Alternative API Documentation (ReDoc)**: `http://localhost:8000/redoc`
- **Health Check**: `http://localhost:8000/health`

### Load Sample Data (Optional)

To populate the database with sample data:

```bash
docker-compose exec backend python scripts/load_sample_data.py
```

This will create:
- 2 schools
- 3 students
- 4 invoices
- 2 payments

## 📚 API Documentation

### Schools

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/schools/` | Create a new school |
| GET | `/schools/` | List all schools (paginated) |
| GET | `/schools/{school_id}` | Get a specific school |
| PUT | `/schools/{school_id}` | Update a school |
| DELETE | `/schools/{school_id}` | Delete a school |

### Students

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/students/` | Create a new student |
| GET | `/students/` | List all students (paginated, optional school filter) |
| GET | `/students/{student_id}` | Get a specific student |
| PUT | `/students/{student_id}` | Update a student |
| DELETE | `/students/{student_id}` | Delete a student |

**Query Parameters for GET /students/:**
- `page` - Page number (default: 1)
- `page_size` - Items per page (default: 20, max: 100)
- `school_id` - Filter by school ID (optional)

### Invoices

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/invoices/` | Create a new invoice |
| GET | `/invoices/` | List all invoices (paginated, optional filters) |
| GET | `/invoices/{invoice_id}` | Get a specific invoice |
| PUT | `/invoices/{invoice_id}` | Update an invoice |
| DELETE | `/invoices/{invoice_id}` | Delete an invoice |

**Query Parameters for GET /invoices/:**
- `page` - Page number (default: 1)
- `page_size` - Items per page (default: 20, max: 100)
- `student_id` - Filter by student ID (optional)
- `school_id` - Filter by school ID (optional)

### Account Status

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/account-status/schools/{school_id}` | Get account status for a school |
| GET | `/account-status/students/{student_id}` | Get account status for a student |

**Response includes:**
- `total_invoiced` - Total amount invoiced
- `total_paid` - Total amount paid
- `total_pending` - Total amount pending
- `invoices` - List of invoices with payment details

### Authentication

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/auth/register` | Register a new user |
| POST | `/auth/login` | Login and get access token |
| GET | `/auth/me` | Get current user information (protected) |

**Password Requirements:**
- Minimum length: 6 characters
- Maximum length: 72 characters (bcrypt limitation)

### Health Check

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Health check endpoint |

## 🔐 Authentication

The API uses JWT (JSON Web Tokens) for authentication.

### Register a New User

```bash
curl -X POST "http://localhost:8000/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "admin",
    "email": "admin@example.com",
    "password": "securepassword123"
  }'
```

**Response:**
```json
{
  "id": 1,
  "username": "admin",
  "email": "admin@example.com",
  "is_active": "true",
  "created_at": "2024-01-12T14:30:00",
  "updated_at": null
}
```

### Login

```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=admin&password=securepassword123"
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### Use Token in Protected Endpoints

```bash
curl "http://localhost:8000/auth/me" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### Protecting Routes

To protect a route, add the authentication dependency:

```python
from app import auth, models
from fastapi import Depends

@router.get("/protected")
def protected_endpoint(
    current_user: models.User = Depends(auth.get_current_active_user)
):
    return {"message": f"Hello {current_user.username}"}
```

## 📄 Pagination

All list endpoints support pagination with two approaches:

### Page-based Pagination (Recommended)

```bash
curl "http://localhost:8000/schools/?page=1&page_size=20"
```

### Offset-based Pagination (Legacy Support)

```bash
curl "http://localhost:8000/schools/?skip=0&limit=20"
```

### Paginated Response Format

```json
{
  "items": [...],
  "total": 150,
  "page": 1,
  "page_size": 20,
  "total_pages": 8,
  "has_next": true,
  "has_previous": false
}
```

### Query Parameters

- `page` (int, default: 1) - Page number (1-indexed)
- `page_size` (int, default: 20, max: 100) - Number of items per page
- `skip` (int, optional) - Alternative to page (number of records to skip)
- `limit` (int, optional) - Alternative to page_size (max records to return)

## 🗄️ Database Migrations

The project uses Alembic for database migrations.

### Create a New Migration

```bash
docker-compose exec backend alembic revision --autogenerate -m "Description of changes"
```

### Apply Migrations

```bash
docker-compose exec backend alembic upgrade head
```

### Rollback Migrations

```bash
docker-compose exec backend alembic downgrade -1
```

### View Migration History

```bash
docker-compose exec backend alembic history
```

## 🧪 Testing

### Run All Tests

```bash
docker-compose exec backend pytest
```

### Run Tests with Coverage

```bash
docker-compose exec backend pytest --cov=app tests/
```

### Run Specific Test File

```bash
docker-compose exec backend pytest tests/test_schools.py
```

### Run Tests with Verbose Output

```bash
docker-compose exec backend pytest -v
```

## 📝 Logging

The application uses file-based logging with automatic rotation:

- **Log Location**: `logs/` directory
- **Main Log File**: `logs/app.log` - Contains all log levels
- **Error Log File**: `logs/error.log` - Contains only ERROR and CRITICAL logs
- **Rotation**: Log files rotate every 15 minutes
- **File Naming**: Rotated files use timestamp suffix (e.g., `app.log.20240112_1430`)
- **Retention**: Keeps the last 100 rotated files

### Log Format

Each log entry includes:
- Timestamp
- Logger name
- Log level
- Filename and line number
- Message

**Example:**
```
2024-01-12 14:30:15 - app.main - INFO - main.py:30 - Starting application...
```

### View Logs

**View application logs:**
```bash
tail -f logs/app.log
```

**View error logs:**
```bash
tail -f logs/error.log
```

**View Docker logs:**
```bash
docker-compose logs -f backend
```

## 📊 Datadog Integration

The application includes Datadog integration with mock implementations. The actual Datadog code is commented and ready to be enabled when the service is available.

### Current Status

- ✅ **Mocks Active**: All Datadog calls use mock implementations
- ✅ **Real Code Available**: Actual Datadog integration code is included but commented
- ✅ **Ready for Production**: Uncomment the actual implementation when Datadog service is available

### Files

- `app/datadog.py` - Main Datadog module with mocks and actual implementation
- `app/middleware/datadog_middleware.py` - HTTP request tracking middleware
- `app/datadog_examples.py` - Integration examples

### Enabling Datadog

1. **Install dependencies** (uncomment in `requirements.txt`):
   ```python
   datadog==0.47.0
   ddtrace==2.0.0
   ```

2. **Uncomment actual implementation** in `app/datadog.py`

3. **Set environment variables** (see Environment Variables section)

4. **Enable middleware** in `app/main.py`:
   ```python
   from ddtrace.contrib.fastapi import TraceMiddleware
   app.add_middleware(TraceMiddleware)
   ```

### Features

- **Metrics**: Track HTTP requests, database queries, business metrics
- **Tracing**: Distributed tracing for requests and database operations
- **Error Tracking**: Automatic error tracking and alerting
- **Performance Monitoring**: Track response times and slow operations

See `app/datadog_examples.py` for detailed integration examples.

## ⚙️ Environment Variables

The following environment variables can be configured in a `.env` file:

### Database Configuration

- `DATABASE_URL` - Full database connection URL (optional, will be constructed if not provided)
- `POSTGRES_USER` - PostgreSQL username (default: `matilda_user`)
- `POSTGRES_PASSWORD` - PostgreSQL password (default: `matilda_password`)
- `POSTGRES_DB` - PostgreSQL database name (default: `matilda_db`)
- `POSTGRES_HOST` - PostgreSQL host (default: `db`)
- `POSTGRES_PORT` - PostgreSQL port (default: `5432`)

### JWT Authentication

- `SECRET_KEY` - JWT secret key (default: `your-secret-key-change-this-in-production`)
- `ALGORITHM` - JWT algorithm (default: `HS256`)
- `ACCESS_TOKEN_EXPIRE_MINUTES` - Token expiration time in minutes (default: `30`)

### Datadog (Optional)

- `DD_AGENT_HOST` - Datadog agent host (default: `localhost`)
- `DD_DOGSTATSD_PORT` - Datadog StatsD port (default: `8125`)
- `DD_TRACE_AGENT_PORT` - Datadog trace agent port (default: `8126`)
- `DD_SERVICE` - Service name for Datadog (default: `matilda-backend`)
- `DD_ENV` - Environment name for Datadog (default: `development`)
- `DD_VERSION` - Service version for Datadog (default: `1.0.0`)

### Example .env File

```env
# Database
DATABASE_URL=postgresql://matilda_user:matilda_password@db:5432/matilda_db
POSTGRES_USER=matilda_user
POSTGRES_PASSWORD=matilda_password
POSTGRES_DB=matilda_db

# JWT
SECRET_KEY=your-super-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

## 💻 Development

### Running Locally (without Docker)

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up environment variables:**
   Create a `.env` file with your configuration

3. **Start PostgreSQL** (if not using Docker)

4. **Initialize database:**
   ```bash
   python -c "from app.database import init_db; init_db()"
   ```

5. **Run the application:**
   ```bash
   uvicorn app.main:app --reload
   ```

### Code Style

The project follows PEP 8 style guidelines. Consider using:
- `black` for code formatting
- `flake8` or `pylint` for linting
- `mypy` for type checking

## 🔧 Troubleshooting

### Common Issues

#### Application won't start

**Check logs:**
```bash
docker-compose logs backend
```

**Common causes:**
- Missing dependencies (check `requirements.txt`)
- Database connection issues
- Port conflicts (check if port 8000 is available)

#### Database connection errors

**Verify database is running:**
```bash
docker-compose ps db
```

**Check database logs:**
```bash
docker-compose logs db
```

**Reset database:**
```bash
docker-compose down -v
docker-compose up -d
```

#### Registration fails

**Check password requirements:**
- Minimum 6 characters
- Maximum 72 characters (bcrypt limitation)

**Check logs for detailed error:**
```bash
docker-compose logs backend | grep -i "registration\|error"
```

#### Pagination not working

**Verify query parameters:**
- Use `page` and `page_size` (recommended)
- Or use `skip` and `limit` (legacy)
- Don't mix both approaches

### Getting Help

1. Check the logs in `logs/` directory
2. Review Docker logs: `docker-compose logs backend`
3. Check API documentation at `http://localhost:8000/docs`
4. Review error messages in the response

## 🛑 Stopping the Services

### Stop Services (Keep Data)

```bash
docker-compose down
```

### Stop Services and Remove Volumes (Delete Data)

```bash
docker-compose down -v
```

### Restart Services

```bash
docker-compose restart backend
```

## 📖 Example API Usage

### Complete Workflow Example

1. **Create a School:**
```bash
curl -X POST "http://localhost:8000/schools/" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Colegio San Patricio",
    "address": "Av. Principal 123",
    "phone": "+54 11 1234-5678",
    "email": "info@sanpatricio.edu.ar"
  }'
```

2. **Create a Student:**
```bash
curl -X POST "http://localhost:8000/students/" \
  -H "Content-Type: application/json" \
  -d '{
    "first_name": "Juan",
    "last_name": "Pérez",
    "email": "juan.perez@example.com",
    "school_id": 1
  }'
```

3. **Create an Invoice:**
```bash
curl -X POST "http://localhost:8000/invoices/" \
  -H "Content-Type: application/json" \
  -d '{
    "invoice_number": "INV-2024-001",
    "student_id": 1,
    "amount": "50000.00",
    "due_date": "2024-02-01T00:00:00",
    "description": "Matrícula y cuota mensual"
  }'
```

4. **Get Account Status:**
```bash
curl "http://localhost:8000/account-status/students/1"
```

## 📄 License

This project is part of a technical assessment for Mattilda.

## 👥 Contributing

When contributing to this project:

1. Follow PEP 8 style guidelines
2. Add tests for new features
3. Update documentation
4. Ensure all tests pass
5. Add appropriate logging

---

**Built with ❤️ for Mattilda**
