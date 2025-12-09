from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import asyncpg
import bcrypt
import os
import asyncio

app = FastAPI(
    title="Authentication API",
    description="Backend API for user authentication",
    version="1.0.0"
)

# CORS middleware to allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database configuration
DATABASE_URL = os.environ.get(
    "DATABASE_URL",
    "postgresql://postgres:postgres@database:5432/userdb"
)

# Pydantic models for request/response
class LoginRequest(BaseModel):
    username: str
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    email: Optional[str] = None

class LoginResponse(BaseModel):
    success: bool
    message: str
    user: Optional[UserResponse] = None

class HealthResponse(BaseModel):
    status: str
    database: str

# Database connection pool
pool: Optional[asyncpg.Pool] = None

def hash_password(password: str) -> str:
    """Hash a password using bcrypt"""
    salt = bcrypt.gensalt(rounds=12)
    return bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')

async def get_pool():
    """Get or create database connection pool"""
    global pool
    if pool is None:
        pool = await asyncpg.create_pool(DATABASE_URL, min_size=2, max_size=10)
    return pool

async def init_database():
    """Initialize database schema and seed test users"""
    db_pool = await get_pool()
    
    async with db_pool.acquire() as conn:
        # Create users table if not exists
        await conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id SERIAL PRIMARY KEY,
                username VARCHAR(50) UNIQUE NOT NULL,
                email VARCHAR(100) NOT NULL,
                password_hash VARCHAR(255) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        print("[Backend] Users table ready")
        
        # Test users with their passwords
        test_users = [
            ('admin', 'admin@example.com', 'admin123'),
            ('user1', 'user1@example.com', 'password1'),
            ('user2', 'user2@example.com', 'password2'),
        ]
        
        for username, email, password in test_users:
            # Generate proper bcrypt hash
            password_hash = hash_password(password)
            
            # Use UPSERT to insert or update
            await conn.execute("""
                INSERT INTO users (username, email, password_hash) 
                VALUES ($1, $2, $3)
                ON CONFLICT (username) DO UPDATE 
                SET password_hash = EXCLUDED.password_hash
            """, username, email, password_hash)
            print(f"[Backend] Upserted user: {username}")
        
        # Verify users were created
        count = await conn.fetchval("SELECT COUNT(*) FROM users")
        print(f"[Backend] Total users in database: {count}")
        
        # List all users for debugging
        users = await conn.fetch("SELECT id, username, email FROM users")
        for user in users:
            print(f"[Backend] User in DB: id={user['id']}, username={user['username']}")

@app.on_event("startup")
async def startup():
    """Initialize database connection on startup"""
    print("[Backend] Starting up...")
    # Wait a bit for database to be ready
    await asyncio.sleep(2)
    try:
        await get_pool()
        print("[Backend] Database connection established")
        # Initialize database and seed users
        await init_database()
        print("[Backend] Database initialization complete")
    except Exception as e:
        print(f"[Backend] Startup error: {e}")
        import traceback
        traceback.print_exc()

@app.on_event("shutdown")
async def shutdown():
    """Close database connection on shutdown"""
    global pool
    if pool:
        await pool.close()
        print("[Backend] Database connection closed")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a password against its hash"""
    return bcrypt.checkpw(
        plain_password.encode('utf-8'),
        hashed_password.encode('utf-8')
    )

@app.get("/api/health", response_model=HealthResponse)
async def health_check():
    """Check API and database health"""
    try:
        db_pool = await get_pool()
        async with db_pool.acquire() as conn:
            await conn.execute("SELECT 1")
        return HealthResponse(status="healthy", database="connected")
    except Exception as e:
        return HealthResponse(status="healthy", database=f"error: {str(e)}")

@app.post("/api/login", response_model=LoginResponse)
async def login(request: LoginRequest):
    """
    Authenticate user with username and password.
    Returns user info on success, error message on failure.
    """
    print(f"[Backend] Login attempt for user: '{request.username}'")
    
    try:
        db_pool = await get_pool()
        async with db_pool.acquire() as conn:
            # Debug: Check all users first
            all_users = await conn.fetch("SELECT id, username FROM users")
            print(f"[Backend] All users in DB: {[(u['id'], u['username']) for u in all_users]}")
            
            # Query user from database - strip whitespace from username
            username = request.username.strip()
            print(f"[Backend] Looking for username: '{username}'")
            
            row = await conn.fetchrow(
                """
                SELECT id, username, email, password_hash 
                FROM users 
                WHERE username = $1
                """,
                username
            )
            
            print(f"[Backend] Query result: {row}")
            
            if row is None:
                print(f"[Backend] User not found: '{username}'")
                return LoginResponse(
                    success=False,
                    message="Invalid username or password"
                )
            
            # Verify password
            if not verify_password(request.password, row['password_hash']):
                print(f"[Backend] Invalid password for user: {request.username}")
                return LoginResponse(
                    success=False,
                    message="Invalid username or password"
                )
            
            print(f"[Backend] Login successful for user: {request.username}")
            return LoginResponse(
                success=True,
                message="Login successful",
                user=UserResponse(
                    id=row['id'],
                    username=row['username'],
                    email=row['email']
                )
            )
            
    except Exception as e:
        print(f"[Backend] Database error: {e}")
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")

@app.get("/")
async def root():
    """Root endpoint - API info"""
    return {
        "message": "Authentication API",
        "docs": "/docs",
        "health": "/api/health"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
