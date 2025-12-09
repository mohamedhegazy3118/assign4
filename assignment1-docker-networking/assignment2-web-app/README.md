# Assignment 2: Three-Container Web Application

## Overview
A complete web application with three containers demonstrating Docker Compose multi-service orchestration:
1. **Frontend**: Next.js with shadcn/ui - User interface for login
2. **Backend**: Python FastAPI - API server for authentication
3. **Database**: PostgreSQL - Stores user credentials

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         Docker Network                          │
│                        (app-network)                            │
│                                                                 │
│  ┌─────────────────┐     ┌─────────────────┐     ┌───────────┐ │
│  │    Frontend     │────▶│     Backend     │────▶│  Database │ │
│  │   (Next.js)     │     │   (FastAPI)     │     │(PostgreSQL)│ │
│  │   Port: 3000    │     │   Port: 8000    │     │ Port: 5432│ │
│  └─────────────────┘     └─────────────────┘     └───────────┘ │
│         │                        │                      │       │
└─────────┼────────────────────────┼──────────────────────┼───────┘
          │                        │                      │
          ▼                        ▼                      ▼
    User Interface           REST API              Data Storage
    (Login Form)         (Authentication)        (User Records)
```

## Project Structure

```
assignment2-web-app/
├── docker-compose.yml       # Orchestrates all containers
├── frontend/                # Next.js + shadcn/ui
│   ├── Dockerfile
│   ├── package.json
│   ├── next.config.js
│   ├── tailwind.config.js
│   ├── components.json
│   ├── app/
│   │   ├── layout.tsx
│   │   ├── page.tsx
│   │   └── globals.css
│   ├── components/
│   │   └── ui/
│   └── lib/
├── backend/                 # FastAPI
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── main.py
│   └── database.py
└── database/
    └── init.sql            # Database initialization script
```

## How to Run

### Prerequisites
- Docker and Docker Compose installed
- Git (optional)

### Quick Start

```bash
# Navigate to the project directory
cd assignment2-web-app

# Build and start all containers
docker-compose up --build

# Or run in detached mode
docker-compose up --build -d

# View logs
docker-compose logs -f

# Stop all containers
docker-compose down

# Stop and remove volumes (clears database)
docker-compose down -v
```

### Access the Application

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

### Default Test Users

The database is pre-populated with test users:

| Username | Password |
|----------|----------|
| admin    | admin123 |
| user1    | password1|
| user2    | password2|

## Container Details

### Frontend (Next.js + shadcn/ui)

- **Base Image**: node:20-alpine
- **Port**: 3000
- **Features**:
  - Modern React with Next.js 14
  - Beautiful UI with shadcn/ui components
  - Tailwind CSS for styling
  - Form validation
  - Responsive design

### Backend (FastAPI)

- **Base Image**: python:3.11-slim
- **Port**: 8000
- **Features**:
  - Fast async Python API
  - Password hashing with bcrypt
  - PostgreSQL integration with asyncpg
  - Automatic API documentation
  - CORS enabled

### Database (PostgreSQL)

- **Image**: postgres:15-alpine
- **Port**: 5432
- **Features**:
  - Persistent data storage
  - Automatic initialization
  - Health checks

## API Endpoints

### POST /api/login
Authenticate a user with username and password.

**Request:**
```json
{
  "username": "admin",
  "password": "admin123"
}
```

**Response (Success):**
```json
{
  "success": true,
  "message": "Login successful",
  "user": {
    "id": 1,
    "username": "admin",
    "email": "admin@example.com"
  }
}
```

**Response (Failure):**
```json
{
  "success": false,
  "message": "Invalid username or password"
}
```

### GET /api/health
Check API health status.

### GET /docs
Interactive API documentation (Swagger UI).

## Docker Compose Configuration Explained

```yaml
services:
  frontend:    # Next.js container
  backend:     # FastAPI container
  database:    # PostgreSQL container

networks:
  app-network: # Shared network for inter-container communication

volumes:
  postgres_data: # Persistent storage for database
```

## Network Communication

- All containers are connected to `app-network`
- Frontend calls Backend using: `http://backend:8000`
- Backend connects to Database using: `postgresql://database:5432`
- Docker's internal DNS resolves service names to IP addresses

## Security Notes

⚠️ **For Development Only**
- Passwords are stored hashed (bcrypt)
- In production, use environment variables for secrets
- Enable HTTPS with proper certificates
- Use secure session management
