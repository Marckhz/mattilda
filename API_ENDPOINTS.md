# API Endpoints Reference

This document lists all API endpoints consumed by the frontend, matching the backend routers.

## Authentication Endpoints (`/auth`)

| Method | Endpoint | Description | Frontend Usage |
|--------|----------|-------------|----------------|
| POST | `/auth/register` | Register a new user | `authApi.register()` - Used in Register component |
| POST | `/auth/login` | Login and get access token | `authApi.login()` - Used in Login component |
| GET | `/auth/me` | Get current user information | `authApi.getCurrentUser()` - Used in AuthContext |

## Schools Endpoints (`/schools`)

| Method | Endpoint | Description | Frontend Usage |
|--------|----------|-------------|----------------|
| GET | `/schools?skip=0&limit=100` | Get list of schools with pagination | `schoolsApi.getAll()` - Used in Schools component |
| GET | `/schools/{school_id}` | Get a school by ID | `schoolsApi.getById()` - Available but not currently used in UI |
| POST | `/schools` | Create a new school | `schoolsApi.create()` - Used in Schools component |
| PUT | `/schools/{school_id}` | Update a school | `schoolsApi.update()` - Used in Schools component |
| DELETE | `/schools/{school_id}` | Delete a school | `schoolsApi.delete()` - Used in Schools component |

## Students Endpoints (`/students`)

| Method | Endpoint | Description | Frontend Usage |
|--------|----------|-------------|----------------|
| GET | `/students?skip=0&limit=100&school_id={id}` | Get list of students with pagination and optional school filter | `studentsApi.getAll()` - Used in Students component |
| GET | `/students/{student_id}` | Get a student by ID | `studentsApi.getById()` - Available but not currently used in UI |
| POST | `/students` | Create a new student | `studentsApi.create()` - Used in Students component |
| PUT | `/students/{student_id}` | Update a student | `studentsApi.update()` - Used in Students component |
| DELETE | `/students/{student_id}` | Delete a student | `studentsApi.delete()` - Used in Students component |

## Invoices Endpoints (`/invoices`)

| Method | Endpoint | Description | Frontend Usage |
|--------|----------|-------------|----------------|
| GET | `/invoices?skip=0&limit=100&student_id={id}&school_id={id}` | Get list of invoices with pagination and optional filters | `invoicesApi.getAll()` - Used in Invoices component |
| GET | `/invoices/{invoice_id}` | Get an invoice by ID | `invoicesApi.getById()` - Available but not currently used in UI |
| POST | `/invoices` | Create a new invoice | `invoicesApi.create()` - Used in Invoices component |
| PUT | `/invoices/{invoice_id}` | Update an invoice | `invoicesApi.update()` - Used in Invoices component |
| DELETE | `/invoices/{invoice_id}` | Delete an invoice | `invoicesApi.delete()` - Used in Invoices component |

## Account Status Endpoints (`/account-status`)

| Method | Endpoint | Description | Frontend Usage |
|--------|----------|-------------|----------------|
| GET | `/account-status/schools/{school_id}` | Get account status for a school | `accountStatusApi.getSchoolStatus()` - Used in AccountStatus component |
| GET | `/account-status/students/{student_id}` | Get account status for a student | `accountStatusApi.getStudentStatus()` - Used in AccountStatus component |

## Implementation Details

### Status Code Handling
- **201 Created**: Used for POST `/auth/register` and POST `/schools`, `/students`, `/invoices`
- **204 No Content**: Used for DELETE operations - properly handled with `validateStatus`
- **401 Unauthorized**: Automatically handled by axios interceptor - redirects to login
- **404 Not Found**: Handled in components with error messages
- **400 Bad Request**: Handled in components with error messages

### Authentication
- All API requests (except `/auth/login` and `/auth/register`) require JWT token
- Token is automatically added to requests via axios interceptor
- Token is stored in `localStorage` and persists across page refreshes

### Error Handling
- All API calls include try-catch error handling in components
- Error messages are extracted from `error.response?.data?.detail`
- User-friendly error messages are displayed in the UI

### Request/Response Formats
- Most endpoints use JSON (`application/json`)
- `/auth/login` uses form-urlencoded (`application/x-www-form-urlencoded`) as required by OAuth2PasswordRequestForm
- All responses are typed with TypeScript interfaces
