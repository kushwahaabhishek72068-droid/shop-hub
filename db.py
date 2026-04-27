# db.py - Database connection functions
import psycopg2
from config import DB_CONFIG
import hashlib

def hash_password(password):
    """Hash password using SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()

def get_db_connection():
    """Create and return database connection"""
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        return conn
    except Exception as e:
        print(f"Database connection error: {e}")
        return None

def create_tables():
    """Create users table if not exists"""
    conn = get_db_connection()
    if not conn:
        print("Cannot create tables: No database connection")
        return False
    
    cur = conn.cursor()
    
    # Create users table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            email VARCHAR(150) UNIQUE NOT NULL,
            phone VARCHAR(20) UNIQUE NOT NULL,
            password TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    conn.commit()
    cur.close()
    conn.close()
    print("✅ Users table created successfully")
    return True

def register_user(name, email, phone, password):
    """Register a new user"""
    conn = get_db_connection()
    if not conn:
        return {"success": False, "message": "Database connection failed"}
    
    cur = conn.cursor()
    
    try:
        # Check if user already exists
        cur.execute("SELECT id FROM users WHERE email = %s OR phone = %s", (email, phone))
        existing = cur.fetchone()
        
        if existing:
            return {"success": False, "message": "User with this email or phone already exists"}
        
        # Insert new user
        hashed_password = hash_password(password)
        cur.execute("""
            INSERT INTO users (name, email, phone, password) 
            VALUES (%s, %s, %s, %s) RETURNING id
        """, (name, email, phone, hashed_password))
        
        user_id = cur.fetchone()[0]
        conn.commit()
        
        return {"success": True, "message": "Registration successful", "user_id": user_id}
        
    except Exception as e:
        conn.rollback()
        return {"success": False, "message": f"Registration failed: {str(e)}"}
    
    finally:
        cur.close()
        conn.close()

def login_user(phone, password):
    """Login user with phone and password"""
    conn = get_db_connection()
    if not conn:
        return {"success": False, "message": "Database connection failed"}
    
    cur = conn.cursor()
    
    try:
        # Get user by phone number
        cur.execute("""
            SELECT id, name, email, phone, password 
            FROM users 
            WHERE phone = %s
        """, (phone,))
        
        user = cur.fetchone()
        
        if not user:
            return {"success": False, "message": "Phone number not found"}
        
        # Verify password
        if user[4] == hash_password(password):
            return {
                "success": True, 
                "message": "Login successful", 
                "user": {
                    "id": user[0],
                    "name": user[1],
                    "email": user[2],
                    "phone": user[3]
                }
            }
        else:
            return {"success": False, "message": "Incorrect password"}
            
    except Exception as e:
        return {"success": False, "message": f"Login failed: {str(e)}"}
    
    finally:
        cur.close()
        conn.close()

def get_user_by_id(user_id):
    """Get user details by ID"""
    conn = get_db_connection()
    if not conn:
        return None
    
    cur = conn.cursor()
    cur.execute("SELECT id, name, email, phone, created_at FROM users WHERE id = %s", (user_id,))
    user = cur.fetchone()
    cur.close()
    conn.close()
    
    return user