from sqlalchemy.orm import Session
from app.core.database import SessionLocal, engine, Base
from app.models.user import User, Role, Permission
from app.core.security import get_password_hash
from app.core.config import settings


def init_db():
    """Initialize database with tables and default data"""
    # Create all tables
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    try:
        # Check if admin user already exists
        existing_admin = db.query(User).filter(User.email == settings.ADMIN_EMAIL).first()
        if existing_admin:
            print("Database already initialized")
            return
        
        # Create default permissions
        permissions_data = [
            # User permissions
            {"name": "users:create", "resource": "users", "action": "create", "description": "Create new users"},
            {"name": "users:read", "resource": "users", "action": "read", "description": "View users"},
            {"name": "users:update", "resource": "users", "action": "update", "description": "Update users"},
            {"name": "users:delete", "resource": "users", "action": "delete", "description": "Delete users"},
            # Role permissions
            {"name": "roles:create", "resource": "roles", "action": "create", "description": "Create roles"},
            {"name": "roles:read", "resource": "roles", "action": "read", "description": "View roles"},
            {"name": "roles:update", "resource": "roles", "action": "update", "description": "Update roles"},
            {"name": "roles:delete", "resource": "roles", "action": "delete", "description": "Delete roles"},
            # Permission permissions
            {"name": "permissions:create", "resource": "permissions", "action": "create", "description": "Create permissions"},
            {"name": "permissions:read", "resource": "permissions", "action": "read", "description": "View permissions"},
            {"name": "permissions:update", "resource": "permissions", "action": "update", "description": "Update permissions"},
            {"name": "permissions:delete", "resource": "permissions", "action": "delete", "description": "Delete permissions"},
        ]
        
        permissions = []
        for perm_data in permissions_data:
            perm = Permission(**perm_data)
            db.add(perm)
            permissions.append(perm)
        
        db.commit()
        print(f"Created {len(permissions)} default permissions")
        
        # Create default roles
        # Admin role with all permissions
        admin_role = Role(
            name="Admin",
            description="Full access to all features"
        )
        admin_role.permissions = permissions
        db.add(admin_role)
        
        # Manager role with user management
        user_permissions = [p for p in permissions if p.resource == "users"]
        manager_role = Role(
            name="Manager",
            description="Can manage users"
        )
        manager_role.permissions = user_permissions
        db.add(manager_role)
        
        # Viewer role with read-only access
        read_permissions = [p for p in permissions if p.action == "read"]
        viewer_role = Role(
            name="Viewer",
            description="Read-only access"
        )
        viewer_role.permissions = read_permissions
        db.add(viewer_role)
        
        db.commit()
        print("Created default roles: Admin, Manager, Viewer")
        
        # Create admin user
        admin_user = User(
            email=settings.ADMIN_EMAIL,
            username="admin",
            full_name="System Administrator",
            hashed_password=get_password_hash(settings.ADMIN_PASSWORD),
            is_superuser=True,
            is_active=True
        )
        admin_user.roles = [admin_role]
        db.add(admin_user)
        db.commit()
        
        print(f"Created admin user: {settings.ADMIN_EMAIL}")
        print(f"Admin password: {settings.ADMIN_PASSWORD}")
        print("\n⚠️  IMPORTANT: Change the admin password after first login!")
        
    except Exception as e:
        print(f"Error initializing database: {e}")
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    print("Initializing database...")
    init_db()
    print("Database initialization complete!")
