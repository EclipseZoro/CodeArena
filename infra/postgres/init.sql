-- Create isolated database for auth/gateway service
-- (core_db is automatically created via POSTGRES_DB)
CREATE DATABASE auth_db;
GRANT ALL PRIVILEGES ON DATABASE auth_db TO codearena;
