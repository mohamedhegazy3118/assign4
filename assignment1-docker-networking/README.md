# Docker Networking Assignments

This repository contains two assignments demonstrating Docker networking and containerized application development.

## 📁 Project Structure

```
assignment1-docker-networking/
├── README.md                           # This file
├── assignment1-two-containers/         # Simple two-container networking demo
│   ├── README.md                       # Detailed documentation
│   ├── docker-compose.yml              # Container orchestration
│   ├── name-service/                   # Container 1: Asks for name
│   │   ├── Dockerfile
│   │   ├── app.py
│   │   ├── requirements.txt
│   │   └── templates/
│   │       └── index.html
│   └── greeting-service/               # Container 2: Returns greeting
│       ├── Dockerfile
│       ├── app.py
│       └── requirements.txt
│
└── assignment2-web-app/                # Three-container web application
    ├── README.md                       # Detailed documentation
    ├── docker-compose.yml              # Container orchestration
    ├── frontend/                       # Next.js + shadcn/ui
    │   ├── Dockerfile
    │   ├── package.json
    │   ├── app/
    │   ├── components/
    │   └── lib/
    ├── backend/                        # FastAPI (Python)
    │   ├── Dockerfile
    │   ├── main.py
    │   └── requirements.txt
    └── database/                       # PostgreSQL initialization
        └── init.sql
```

---

## 🎯 Assignment 1: Two-Container Application

**Objective:** Create a simple containerized application with two containers that communicate over a Docker network.

### How It Works

1. **Container 1 (name-service):** A Flask web application that asks the client for their name
2. **Container 2 (greeting-service):** Receives the name and returns "Hello + client name"

### Quick Start

```bash
cd assignment1-two-containers
docker-compose up --build
```

Then open http://localhost:5000

### Docker Network Commands

| Command | Description |
|---------|-------------|
| `docker network create <name>` | Create a new network |
| `docker network ls` | List all networks |
| `docker network inspect <name>` | Show network details |
| `docker network connect <network> <container>` | Connect container to network |
| `docker network disconnect <network> <container>` | Disconnect container |
| `docker network rm <name>` | Remove a network |
| `docker network prune` | Remove unused networks |

### Types of Docker Networks

| Type | Description | Use Case |
|------|-------------|----------|
| **Bridge** | Default. Containers on same bridge can communicate | Single-host container communication |
| **Host** | No network isolation from Docker host | Maximum network performance |
| **None** | Disables networking completely | Security-sensitive workloads |
| **Overlay** | Multi-host networking | Docker Swarm services |
| **Macvlan** | Assigns MAC address to containers | Legacy applications needing physical network access |
| **IPvlan** | Similar to Macvlan with shared MAC | Containers needing unique IPs |

---

## 🎯 Assignment 2: Three-Container Web Application

**Objective:** Create a complete web application with frontend, backend, and database containers demonstrating user authentication.

### Architecture

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   Frontend  │────▶│   Backend   │────▶│  Database   │
│  (Next.js)  │     │  (FastAPI)  │     │(PostgreSQL) │
│  Port: 3000 │     │  Port: 8000 │     │ Port: 5432  │
└─────────────┘     └─────────────┘     └─────────────┘
```

### Technologies Used

- **Frontend:** Next.js 14, React, Tailwind CSS, shadcn/ui
- **Backend:** Python, FastAPI, asyncpg, bcrypt
- **Database:** PostgreSQL 15

### Quick Start

```bash
cd assignment2-web-app
docker-compose up --build
```

Then:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

### Test Credentials

| Username | Password |
|----------|----------|
| admin | admin123 |
| user1 | password1 |
| user2 | password2 |

---

## 🔧 Prerequisites

- [Docker](https://docs.docker.com/get-docker/) (20.10+)
- [Docker Compose](https://docs.docker.com/compose/install/) (2.0+)

## 📝 Common Commands

```bash
# Build and start containers
docker-compose up --build

# Start in background
docker-compose up -d

# View logs
docker-compose logs -f

# Stop containers
docker-compose down

# Stop and remove volumes
docker-compose down -v

# List running containers
docker ps

# View network details
docker network ls
docker network inspect <network-name>
```

## 🏗️ Key Concepts Demonstrated

1. **Docker Networking:** Custom bridge networks for container communication
2. **Docker Compose:** Multi-container orchestration
3. **Dockerfile Best Practices:** Multi-stage builds, layer caching
4. **Service Discovery:** Using container names as hostnames
5. **Health Checks:** Ensuring service availability before connections
6. **Volume Persistence:** Database data persistence
7. **Environment Variables:** Configuration management

## 📚 Additional Resources

- [Docker Networking Documentation](https://docs.docker.com/network/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [Next.js Documentation](https://nextjs.org/docs)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [shadcn/ui Documentation](https://ui.shadcn.com/)
