# Assignment 1: Two-Container Application with Docker Networking

## Overview
This application demonstrates Docker networking with two containers:
1. **name-service**: A Flask app that asks the client for their name
2. **greeting-service**: A Flask app that receives the name and prints "Hello + client name"

## Architecture
```
┌─────────────────┐     HTTP Request     ┌───────────────────┐
│  name-service   │ ──────────────────▶  │  greeting-service │
│   (Port 5000)   │                      │    (Port 5001)    │
│                 │ ◀────────────────── │                   │
│  Asks for name  │     Hello + Name     │  Returns greeting │
└─────────────────┘                      └───────────────────┘
         │                                        │
         └────────────────┬───────────────────────┘
                          │
                 ┌────────▼────────┐
                 │  Docker Network │
                 │  (my-app-network)│
                 └─────────────────┘
```

## Docker Network Commands

### Creating Networks
```bash
# Create a bridge network
docker network create my-app-network

# Create a network with specific driver
docker network create --driver bridge my-app-network

# Create a network with custom subnet
docker network create --subnet=172.18.0.0/16 my-app-network
```

### Managing Networks
```bash
# List all networks
docker network ls

# Inspect a network (shows containers connected, IP addresses, etc.)
docker network inspect my-app-network

# Remove a network
docker network rm my-app-network

# Remove all unused networks
docker network prune
```

### Connecting Containers to Networks
```bash
# Connect a running container to a network
docker network connect my-app-network container_name

# Disconnect a container from a network
docker network disconnect my-app-network container_name

# Run a container and connect to a network
docker run --network my-app-network image_name
```

## Types of Docker Networks

### 1. Bridge Network (Default)
- **Description**: The default network driver. Containers on the same bridge network can communicate.
- **Use Case**: Standalone containers that need to communicate on the same Docker host.
- **Command**: `docker network create --driver bridge my-bridge`

### 2. Host Network
- **Description**: Removes network isolation between container and Docker host.
- **Use Case**: When you need maximum network performance or the container needs to access host network directly.
- **Command**: `docker run --network host image_name`

### 3. None Network
- **Description**: Disables all networking for the container.
- **Use Case**: When container doesn't need network access (security-sensitive workloads).
- **Command**: `docker run --network none image_name`

### 4. Overlay Network
- **Description**: Connects multiple Docker daemons together for swarm services.
- **Use Case**: Multi-host networking, Docker Swarm services.
- **Command**: `docker network create --driver overlay my-overlay`

### 5. Macvlan Network
- **Description**: Assigns a MAC address to containers, making them appear as physical devices.
- **Use Case**: Legacy applications that expect to be directly connected to physical network.
- **Command**: `docker network create --driver macvlan --subnet=192.168.1.0/24 --gateway=192.168.1.1 -o parent=eth0 my-macvlan`

### 6. IPvlan Network
- **Description**: Similar to Macvlan but uses same MAC address with different IP addresses.
- **Use Case**: When you need containers with unique IPs but shared MAC address.
- **Command**: `docker network create --driver ipvlan my-ipvlan`

## How to Run This Application

### Option 1: Using Docker Compose (Recommended)
```bash
# Build and start all containers
docker-compose up --build

# Run in detached mode
docker-compose up --build -d

# Stop containers
docker-compose down
```

### Option 2: Manual Docker Commands
```bash
# Step 1: Create the network
docker network create my-app-network

# Step 2: Build images
docker build -t name-service ./name-service
docker build -t greeting-service ./greeting-service

# Step 3: Run containers
docker run -d --name greeting-service --network my-app-network -p 5001:5001 greeting-service
docker run -d --name name-service --network my-app-network -p 5000:5000 name-service

# Step 4: Test the application
# Open browser at http://localhost:5000
```

## Testing
1. Open your browser and navigate to `http://localhost:5000`
2. Enter your name in the input field
3. Click "Submit"
4. The greeting-service will return "Hello, [your name]!"

## Network Communication Explanation
- Both containers are connected to `my-app-network`
- Containers can communicate using their service names as hostnames
- `name-service` calls `http://greeting-service:5001/greet` to get the greeting
- Docker's internal DNS resolves `greeting-service` to the container's IP address
