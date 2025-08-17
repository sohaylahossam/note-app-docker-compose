# Flask Notes App with Docker Compose

A simple note-taking web application built with Python Flask and MySQL, containerized with Docker and orchestrated with Docker Compose.

## Features
- Add and view notes via web UI or API
- Persistent MySQL storage using Docker volumes
- JSON API for programmatic access
- Lightweight and reproducible development environment

## Prerequisites
- Docker Engine (v20.10+)
- Docker Compose (v2.0+)
- Git (optional)

## Quick Start
```bash
# Clone the repository
git clone https://github.com/sohaylahossam/note-app-docker-compose.git
cd note-app-docker-compose

# Copy environment variables
cp .env.example .env

# Build and start containers
docker compose up --build -d

# Access the app at:
http://localhost:5000

## Troubleshooting steps

# Check logs for specific errors:
docker compose logs

# 1. Verify MySQL is running:
docker compose exec db mysqladmin ping

# 2. Check database logs:
docker compose logs db

# 3. Reinitialize the database (warning: deletes data):
docker compose down -v
docker compose up -d

# 4. Manually inspect the database:
docker compose exec db mysql -u root -p$MYSQL_ROOT_PASSWORD notes
> SHOW TABLES;  # Should show `notes` table

