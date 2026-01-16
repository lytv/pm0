-- Create schemas for different services
CREATE SCHEMA IF NOT EXISTS auth;
CREATE SCHEMA IF NOT EXISTS app;
CREATE SCHEMA IF NOT EXISTS acontext;

-- Grant permissions
GRANT ALL PRIVILEGES ON SCHEMA auth TO pmagent;
GRANT ALL PRIVILEGES ON SCHEMA app TO pmagent;
GRANT ALL PRIVILEGES ON SCHEMA acontext TO pmagent;

-- Set default search path
ALTER DATABASE pmagent SET search_path TO public, auth, app, acontext;
