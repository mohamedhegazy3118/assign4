-- Database initialization script for user authentication
-- This script runs automatically when the PostgreSQL container starts
-- The backend will handle table creation and user seeding

-- Just ensure the database is ready
SELECT 1;

-- Grant permissions
GRANT ALL PRIVILEGES ON TABLE users TO postgres;
GRANT USAGE, SELECT ON SEQUENCE users_id_seq TO postgres;

-- Display inserted users (for debugging)
SELECT id, username, email, created_at FROM users;
