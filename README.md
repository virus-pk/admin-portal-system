# Admin Portal System

A professional full-stack admin portal with role-based access control (RBAC), built with FastAPI and React.

## Features

- 🔐 **JWT Authentication** - Secure token-based authentication with access and refresh tokens
- 👥 **User Management** - Complete CRUD operations for user accounts
- 🛡️ **Role-Based Access Control** - Granular permissions system with custom roles
- 🎨 **Modern UI** - Clean, professional interface built with Material-UI
- 📱 **Responsive Design** - Works seamlessly on desktop and mobile devices
- 🔄 **Auto Token Refresh** - Automatic token renewal for uninterrupted sessions

## Tech Stack

### Backend
- **FastAPI** - Modern, fast Python web framework
- **SQLAlchemy** - SQL toolkit and ORM
- **PostgreSQL** - Robust relational database
- **Pydantic** - Data validation using Python type hints
- **JWT** - Secure token-based authentication
- **Bcrypt** - Password hashing

### Frontend
- **React 19** - UI library
- **TypeScript** - Type-safe JavaScript
- **Vite** - Fast build tool and dev server
- **Material-UI** - React component library
- **Zustand** - Lightweight state management
- **React Router** - Client-side routing
- **Axios** - HTTP client

## Quick Start

### Prerequisites

- Python 3.9 or higher
- Node.js 18 or higher
- PostgreSQL 12 or higher

### Backend Setup

1. **Create and activate virtual environment:**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up database:**
   ```bash
   # Create PostgreSQL database
   createdb admin_portal
   
   # Or using psql
   psql -U postgres -c "CREATE DATABASE admin_portal;"
   ```

4. **Configure environment:**
   ```bash
   cp .env.example .env
   # Edit .env with your database credentials and secrets
   ```

5. **Initialize database with default data:**
   ```bash
   python -m app.utils.init_db
   ```
   This creates:
   - Admin, Manager, and Viewer roles
   - Default permissions
   - Admin user account

6. **Run the backend:**
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```
   
   API will be available at:
   - API: http://localhost:8000
   - Swagger UI: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc

### Frontend Setup

1. **Install dependencies:**
   ```bash
   cd frontend
   npm install
   ```

2. **Configure environment:**
   ```bash
   cp .env.example .env
   # Edit .env if your backend is not on http://localhost:8000
   ```

3. **Run the development server:**
   ```bash
   npm run dev
   ```
   
   Frontend will be available at http://localhost:5173

### Default Credentials

After running `init_db.py`, use these credentials to log in:

- **Email:** `admin@example.com`
- **Password:** `admin123`

⚠️ **IMPORTANT:** Change the admin password immediately after first login!

## Project Structure

```
admin-portal-system/
├── backend/
│   ├── app/
│   │   ├── core/           # Configuration and utilities
│   │   ├── models/         # SQLAlchemy database models
│   │   ├── schemas/        # Pydantic validation schemas
│   │   ├── routers/        # API endpoints
│   │   ├── middleware/     # Authentication & authorization
│   │   └── utils/          # Utility functions
│   ├── requirements.txt
│   └── .env.example
└── frontend/
    ├── src/
    │   ├── components/     # Reusable UI components
    │   ├── pages/          # Page-level components
    │   ├── layouts/        # Layout wrappers
    │   ├── services/       # API client and services
    │   ├── store/          # State management
    │   └── types/          # TypeScript definitions
    ├── package.json
    └── .env.example
```

## Architecture

### Authentication Flow

1. User logs in with email and password
2. Backend validates credentials and returns JWT tokens (access + refresh)
3. Frontend stores tokens in localStorage via Zustand
4. Access token is added to all API requests via Axios interceptor
5. When access token expires, refresh token automatically renews it
6. If refresh fails, user is redirected to login

### Permission System

The system uses a three-tier RBAC model:

**User → Role → Permission**

- **Permissions** are defined as `{resource}:{action}` (e.g., `users:create`)
- **Roles** are collections of permissions
- **Users** can have multiple roles
- **Superusers** bypass all permission checks

### Default Roles

- **Admin** - Full access to all features
- **Manager** - Can manage users only
- **Viewer** - Read-only access to all resources

### API Endpoints

#### Authentication (`/api/auth`)
- `POST /login` - Login and get tokens
- `POST /refresh` - Refresh access token
- `POST /logout` - Logout (client-side)
- `GET /me` - Get current user info

#### Users (`/api/users`)
- `GET /` - List all users
- `GET /{id}` - Get user by ID
- `POST /` - Create new user
- `PUT /{id}` - Update user
- `DELETE /{id}` - Delete user
- `POST /invite` - Invite user via email (stub)

#### Roles (`/api/roles`)
- `GET /` - List all roles
- `GET /{id}` - Get role by ID
- `POST /` - Create new role
- `PUT /{id}` - Update role
- `DELETE /{id}` - Delete role

#### Permissions (`/api/permissions`)
- `GET /` - List all permissions
- `POST /` - Create new permission

## Development

### Running Tests

```bash
# Backend tests (when implemented)
cd backend
pytest

# Frontend linting
cd frontend
npm run lint
```

### Building for Production

```bash
# Backend
cd backend
# Use a production WSGI server like Gunicorn
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker

# Frontend
cd frontend
npm run build
# Serve the dist/ directory with any static file server
```

## Security Considerations

- Change `SECRET_KEY` in production
- Use strong passwords (min 8 chars, 1 digit, 1 uppercase)
- Never commit `.env` files with real credentials
- Use HTTPS in production
- Regularly rotate JWT secrets
- Implement rate limiting for authentication endpoints

## Adding New Resources

To add a new protected resource (e.g., "reports"):

1. **Create permissions** in `init_db.py` or via API:
   ```python
   {"name": "reports:create", "resource": "reports", "action": "create"}
   {"name": "reports:read", "resource": "reports", "action": "read"}
   ```

2. **Assign permissions** to appropriate roles

3. **Protect endpoints** with permission middleware:
   ```python
   @router.get("/api/reports/")
   async def get_reports(
       current_user: User = Depends(require_permission("reports", "read"))
   ):
       # Endpoint logic
   ```

## Troubleshooting

### Database Connection Errors
- Ensure PostgreSQL is running
- Check `DATABASE_URL` in `.env`
- Verify database exists: `psql -l`

### 401 Unauthorized Errors
- Clear localStorage and re-login
- Check if tokens are expired
- Verify backend is running

### CORS Errors
- Add your frontend URL to `CORS_ORIGINS` in `backend/app/core/config.py`

## License

MIT License - feel free to use this project for your own purposes.

## Support

For issues or questions, please check the API documentation at http://localhost:8000/docs
