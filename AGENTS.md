# AGENTS.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

## Project Overview

This is a full-stack admin portal system with role-based access control (RBAC). The project consists of:
- **Backend**: Python FastAPI REST API with PostgreSQL database
- **Frontend**: React + TypeScript + Vite with Material-UI

## Project Structure

```
admin-portal-system/
├── backend/           # Python FastAPI backend
│   ├── app/
│   │   ├── core/      # Configuration, database, security utilities
│   │   ├── models/    # SQLAlchemy database models (User, Role, Permission)
│   │   ├── schemas/   # Pydantic validation schemas
│   │   ├── routers/   # API endpoints (auth, users, roles)
│   │   ├── middleware/# Authentication & authorization middleware
│   │   ├── services/  # Business logic layer
│   │   └── utils/     # Utility functions including init_db.py
│   └── requirements.txt
└── frontend/          # React TypeScript frontend
    ├── src/
    │   ├── components/# Reusable UI components
    │   ├── pages/     # Page-level components
    │   ├── layouts/   # Layout wrappers (dashboard, auth)
    │   ├── services/  # API client and service layer
    │   ├── store/     # Zustand state management
    │   ├── types/     # TypeScript type definitions
    │   └── utils/     # Helper functions
    └── package.json
```

## Essential Commands

### Backend Development

**Setup and initialization:**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

# Initialize database with tables and default data (Admin, Manager, Viewer roles)
python -m app.utils.init_db
```

**Running the backend:**
```bash
cd backend
source venv/bin/activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**API Documentation:**
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### Frontend Development

**Setup:**
```bash
cd frontend
npm install
```

**Running the frontend:**
```bash
cd frontend
npm run dev          # Development server (default: http://localhost:5173)
npm run build        # Production build
npm run preview      # Preview production build
npm run lint         # Run ESLint
```

### Database Setup

**PostgreSQL setup (required before running backend):**
```bash
# Create database
createdb admin_portal

# Or using psql
psql -U postgres -c "CREATE DATABASE admin_portal;"
```

**Environment configuration:**
Create `backend/.env` file with:
```
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/admin_portal
SECRET_KEY=your-secret-key-change-in-production
ADMIN_EMAIL=admin@example.com
ADMIN_PASSWORD=Admin123!
```

## Architecture Details

### Authentication & Authorization System

**JWT-based authentication:**
- Access tokens expire in 30 minutes (configurable via `ACCESS_TOKEN_EXPIRE_MINUTES`)
- Refresh tokens expire in 7 days (configurable via `REFRESH_TOKEN_EXPIRE_DAYS`)
- Token refresh is handled automatically by frontend axios interceptor

**Permission system architecture:**
- Three-tier RBAC: User → Role → Permission
- Permission format: `{resource}:{action}` (e.g., "users:create", "roles:read")
- Superusers bypass all permission checks
- Middleware `require_permission(resource, action)` can be used as FastAPI dependency

**Default roles created on init:**
- **Admin**: All permissions across all resources
- **Manager**: Full CRUD on users resource only
- **Viewer**: Read-only access to all resources

### Database Models & Relationships

**Many-to-many relationships:**
- `user_roles`: Links User ↔ Role (cascade delete on both sides)
- `role_permissions`: Links Role ↔ Permission (cascade delete on both sides)

**Key model behaviors:**
- Users have `is_superuser` flag that grants all permissions
- Users have `is_active` flag to soft-disable accounts
- Timestamps: `created_at` auto-set, `updated_at` auto-updates

### Frontend State Management

**Zustand store (`authStore.ts`):**
- Persists to localStorage as 'auth-storage'
- Stores: user object, access_token, refresh_token, isAuthenticated flag
- Methods: `setAuth()`, `clearAuth()`, `updateUser()`

**API client (`services/api.ts`):**
- Axios instance with base URL from `VITE_API_URL` env var (default: http://localhost:8000)
- Request interceptor: Auto-adds Bearer token to Authorization header
- Response interceptor: Auto-refreshes expired tokens, redirects to login on auth failure

### API Router Organization

**Auth endpoints (`/api/auth`):**
- POST `/login` - Returns access + refresh tokens
- POST `/refresh` - Refresh access token using refresh token
- POST `/logout` - Client-side token cleanup
- GET `/me` - Get current user info

**User endpoints (`/api/users`):**
- Full CRUD requires specific permissions (users:create, users:read, users:update, users:delete)
- POST `/invite` - User invitation stub (requires email integration)

**Role & Permission endpoints (`/api`):**
- All endpoints require superuser access
- Roles can be assigned multiple permissions
- Permissions define resource + action pairs

## Important Implementation Notes

### Adding New Permissions

When adding new resources or actions, permissions must be:
1. Created in database (via `/api/permissions` POST or in `init_db.py`)
2. Assigned to appropriate roles
3. Protected via `require_permission(resource, action)` in route dependencies

Example:
```python
@router.get("/api/reports/")
async def get_reports(
    current_user: User = Depends(require_permission("reports", "read"))
):
    # Endpoint logic
```

### Password Validation Requirements

Passwords must meet these criteria (enforced in Pydantic schemas):
- Minimum 8 characters
- At least one digit
- At least one uppercase letter

### CORS Configuration

Default allowed origins: `["http://localhost:3000", "http://localhost:5173"]`
Modify in `backend/app/core/config.py` → `CORS_ORIGINS` for additional origins.

### Frontend Environment Variables

Create `frontend/.env` file:
```
VITE_API_URL=http://localhost:8000
```

## Common Pitfalls

1. **Database not initialized**: Always run `python -m app.utils.init_db` before first backend start
2. **PostgreSQL not running**: Backend requires active PostgreSQL instance
3. **Virtual environment**: Always activate venv before running backend commands
4. **Port conflicts**: Backend uses 8000, frontend uses 5173 by default
5. **Token expiry**: If getting 401 errors, tokens may be expired - clear localStorage and re-login

## Security Considerations

- Default admin credentials in `config.py` should be changed immediately in production
- SECRET_KEY must be changed from default value
- DATABASE_URL should never be committed if it contains real credentials
- Use environment variables for all sensitive configuration

## API Testing

Default admin credentials (after running init_db.py):
- Email: `admin@example.com`
- Password: `admin123` (or value from ADMIN_PASSWORD env var)

Use these to authenticate and test API endpoints via Swagger UI or Postman.
