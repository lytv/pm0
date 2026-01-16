# PM Agent Full MVP Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Build a production-ready AI-powered Product Management assistant with chat interface, authentication, RAG-powered knowledge retrieval, specialized agents, and observability.

**Architecture:**
- Frontend: Next.js 14 with Vercel AI Chatbot components, Better Auth for authentication
- Backend: FastAPI with LangChain agents, streaming SSE responses
- Data: PostgreSQL (shared, multi-schema), Qdrant (vectors), Redis (cache), MinIO (storage)
- Platform: Acontext for session tracking and task observation
- Deployment: Docker Compose stack with 9+ services

**Tech Stack:**
- Frontend: Next.js 14, TypeScript, shadcn/ui, AI SDK, Better Auth
- Backend: FastAPI, Python 3.11, LangChain, CrewAI, SQLAlchemy, Alembic
- Database: PostgreSQL 15, Qdrant, Redis 7, MinIO
- LLM: Claude API (Anthropic), OpenAI embeddings
- Infrastructure: Docker Compose, GitHub Actions

**Timeline:** 14 weeks (3.5 months) with 4-5 FTE

**UPDATED:** Using Vercel AI Chatbot template to accelerate frontend development (saves 2 weeks)

---

## Prerequisites

**Required tools:**
- Docker Desktop 24+ and Docker Compose
- Node.js 20+ and npm
- Python 3.11+
- Git
- VS Code (recommended) or preferred editor

**API Keys needed:**
- Anthropic API key (Claude)
- OpenAI API key (embeddings)
- GitHub OAuth App credentials
- Google OAuth credentials

**Before starting:**
1. Clone repository to dedicated worktree
2. Verify Docker is running: `docker --version`
3. Verify Node: `node --version` (should be 20+)
4. Verify Python: `python --version` (should be 3.11+)

---

## Phase 1: Infrastructure Foundation (Weeks 1-2)

### Task 1: Docker Compose Base Setup

**Files:**
- Create: `docker-compose.yml`
- Create: `.env.example`
- Create: `.gitignore`
- Create: `README.md`

**Step 1: Create .gitignore**

```bash
# Create .gitignore
cat > .gitignore << 'EOF'
# Environment
.env
.env.local

# Python
__pycache__/
*.py[cod]
*$py.class
.Python
venv/
env/
.venv

# Node
node_modules/
.next/
out/
dist/
.turbo

# IDEs
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Logs
*.log
logs/

# Database
*.db
*.sqlite

# Docker
volumes/
backups/
EOF
```

**Step 2: Create .env.example**

```bash
cat > .env.example << 'EOF'
# LLM Providers
ANTHROPIC_API_KEY=sk-ant-api03-...
OPENAI_API_KEY=sk-...

# Database
DATABASE_URL=postgresql://pmagent:pmagent123@postgres:5432/pmagent
POSTGRES_USER=pmagent
POSTGRES_PASSWORD=pmagent123
POSTGRES_DB=pmagent

# Redis
REDIS_URL=redis://redis:6379

# MinIO (S3-compatible storage)
MINIO_ENDPOINT=minio:9000
MINIO_ACCESS_KEY=minioadmin
MINIO_SECRET_KEY=minioadmin123
MINIO_BUCKET=pmagent

# Better Auth
BETTER_AUTH_SECRET=your-secret-key-change-in-production
BETTER_AUTH_URL=http://localhost:3001
GITHUB_CLIENT_ID=your-github-client-id
GITHUB_CLIENT_SECRET=your-github-client-secret
GOOGLE_CLIENT_ID=your-google-client-id.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=your-google-client-secret

# Acontext
ACONTEXT_API_URL=http://acontext-api:8029
ACONTEXT_SPACE_ID=pm-agent

# Application
FRONTEND_URL=http://localhost:3001
BACKEND_URL=http://localhost:8000
NODE_ENV=development
EOF
```

**Step 3: Create docker-compose.yml**

```yaml
cat > docker-compose.yml << 'EOF'
version: '3.8'

services:
  # PostgreSQL Database
  postgres:
    image: postgres:15-alpine
    container_name: pmagent-postgres
    environment:
      POSTGRES_USER: ${POSTGRES_USER}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
      POSTGRES_DB: ${POSTGRES_DB}
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./init-db.sql:/docker-entrypoint-initdb.d/init-db.sql
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U ${POSTGRES_USER}"]
      interval: 10s
      timeout: 5s
      retries: 5
    networks:
      - pmagent-network

  # Redis Cache
  redis:
    image: redis:7-alpine
    container_name: pmagent-redis
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 10s
      timeout: 5s
      retries: 5
    networks:
      - pmagent-network

  # Qdrant Vector Database
  qdrant:
    image: qdrant/qdrant:latest
    container_name: pmagent-qdrant
    ports:
      - "6333:6333"
      - "6334:6334"
    volumes:
      - qdrant_data:/qdrant/storage
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:6333/healthz"]
      interval: 10s
      timeout: 5s
      retries: 5
    networks:
      - pmagent-network

  # MinIO Object Storage
  minio:
    image: minio/minio:latest
    container_name: pmagent-minio
    command: server /data --console-address ":9001"
    environment:
      MINIO_ROOT_USER: ${MINIO_ACCESS_KEY}
      MINIO_ROOT_PASSWORD: ${MINIO_SECRET_KEY}
    ports:
      - "9000:9000"
      - "9001:9001"
    volumes:
      - minio_data:/data
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:9000/minio/health/live"]
      interval: 10s
      timeout: 5s
      retries: 5
    networks:
      - pmagent-network

  # RabbitMQ Message Queue
  rabbitmq:
    image: rabbitmq:3-management-alpine
    container_name: pmagent-rabbitmq
    environment:
      RABBITMQ_DEFAULT_USER: pmagent
      RABBITMQ_DEFAULT_PASS: pmagent123
    ports:
      - "5672:5672"
      - "15672:15672"
    volumes:
      - rabbitmq_data:/var/lib/rabbitmq
    healthcheck:
      test: ["CMD", "rabbitmq-diagnostics", "ping"]
      interval: 10s
      timeout: 5s
      retries: 5
    networks:
      - pmagent-network

  # Acontext API (placeholder - will be configured later)
  acontext-api:
    image: acontext/api:latest
    container_name: pmagent-acontext-api
    environment:
      DATABASE_URL: ${DATABASE_URL}
    ports:
      - "8029:8029"
    depends_on:
      postgres:
        condition: service_healthy
    networks:
      - pmagent-network
    profiles:
      - acontext

  # Acontext UI (placeholder)
  acontext-ui:
    image: acontext/ui:latest
    container_name: pmagent-acontext-ui
    environment:
      ACONTEXT_API_URL: http://acontext-api:8029
    ports:
      - "3000:3000"
    depends_on:
      - acontext-api
    networks:
      - pmagent-network
    profiles:
      - acontext

  # Backend (FastAPI) - will be built locally
  backend:
    build:
      context: ./backend
      dockerfile: Dockerfile
    container_name: pmagent-backend
    environment:
      DATABASE_URL: ${DATABASE_URL}
      REDIS_URL: ${REDIS_URL}
      ANTHROPIC_API_KEY: ${ANTHROPIC_API_KEY}
      OPENAI_API_KEY: ${OPENAI_API_KEY}
      ACONTEXT_API_URL: ${ACONTEXT_API_URL}
    ports:
      - "8000:8000"
    volumes:
      - ./backend:/app
      - backend_cache:/root/.cache
    depends_on:
      postgres:
        condition: service_healthy
      redis:
        condition: service_healthy
      qdrant:
        condition: service_healthy
    networks:
      - pmagent-network
    profiles:
      - app

  # Frontend (Next.js) - will be built locally
  frontend:
    build:
      context: ./frontend
      dockerfile: Dockerfile
    container_name: pmagent-frontend
    environment:
      NEXT_PUBLIC_BACKEND_URL: ${BACKEND_URL}
      BETTER_AUTH_SECRET: ${BETTER_AUTH_SECRET}
      BETTER_AUTH_URL: ${BETTER_AUTH_URL}
      GITHUB_CLIENT_ID: ${GITHUB_CLIENT_ID}
      GITHUB_CLIENT_SECRET: ${GITHUB_CLIENT_SECRET}
      GOOGLE_CLIENT_ID: ${GOOGLE_CLIENT_ID}
      GOOGLE_CLIENT_SECRET: ${GOOGLE_CLIENT_SECRET}
      DATABASE_URL: ${DATABASE_URL}
    ports:
      - "3001:3001"
    volumes:
      - ./frontend:/app
      - frontend_cache:/app/.next
    depends_on:
      postgres:
        condition: service_healthy
      backend:
        condition: service_started
    networks:
      - pmagent-network
    profiles:
      - app

volumes:
  postgres_data:
  redis_data:
  qdrant_data:
  minio_data:
  rabbitmq_data:
  backend_cache:
  frontend_cache:

networks:
  pmagent-network:
    driver: bridge
EOF
```

**Step 4: Create database initialization script**

```sql
cat > init-db.sql << 'EOF'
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
EOF
```

**Step 5: Create README.md**

```markdown
cat > README.md << 'EOF'
# PM Agent - AI-Powered Product Management Assistant

## Quick Start

### Prerequisites
- Docker Desktop 24+
- Node.js 20+
- Python 3.11+

### Setup

1. Clone repository
2. Copy environment variables:
   ```bash
   cp .env.example .env
   ```
3. Edit `.env` with your API keys
4. Start infrastructure services:
   ```bash
   docker-compose up -d postgres redis qdrant minio rabbitmq
   ```
5. Verify services are healthy:
   ```bash
   docker-compose ps
   ```

All services should show "healthy" status.

### Development

Backend:
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Frontend:
```bash
cd frontend
npm install
npm run dev
```

### Access Points

- Frontend: http://localhost:3001
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs
- Qdrant Dashboard: http://localhost:6333/dashboard
- MinIO Console: http://localhost:9001
- RabbitMQ Management: http://localhost:15672

### Testing

Backend:
```bash
cd backend
pytest
```

Frontend:
```bash
cd frontend
npm test
```

## Architecture

See `docs/architecture.md` for detailed architecture documentation.

## License

Internal Use Only
EOF
```

**Step 6: Test infrastructure**

```bash
# Copy .env.example to .env
cp .env.example .env

# Start infrastructure services
docker-compose up -d postgres redis qdrant minio rabbitmq

# Wait for services to be healthy (30 seconds)
sleep 30

# Check status
docker-compose ps
```

**Expected output:** All services should show "healthy" or "Up" status

**Step 7: Commit**

```bash
git add docker-compose.yml .env.example .gitignore init-db.sql README.md
git commit -m "feat: add docker infrastructure setup

- PostgreSQL 15 with multi-schema support
- Redis cache
- Qdrant vector database
- MinIO object storage
- RabbitMQ message queue
- Health checks for all services
- Environment variable template"
```

---

### Task 2: Backend Project Structure

**Files:**
- Create: `backend/Dockerfile`
- Create: `backend/requirements.txt`
- Create: `backend/pyproject.toml`
- Create: `backend/app/__init__.py`
- Create: `backend/app/main.py`
- Create: `backend/app/core/config.py`
- Create: `backend/tests/conftest.py`
- Create: `backend/.gitignore`

**Step 1: Create backend directory structure**

```bash
mkdir -p backend/app/core backend/app/api backend/app/services backend/app/models backend/tests
touch backend/app/__init__.py backend/app/core/__init__.py backend/app/api/__init__.py backend/app/services/__init__.py backend/app/models/__init__.py
```

**Step 2: Create backend/requirements.txt**

```txt
cat > backend/requirements.txt << 'EOF'
# Web Framework
fastapi==0.109.0
uvicorn[standard]==0.27.0
python-multipart==0.0.6

# Database
sqlalchemy==2.0.25
alembic==1.13.1
psycopg2-binary==2.9.9
asyncpg==0.29.0

# Redis
redis==5.0.1
hiredis==2.3.2

# LLM & AI
anthropic==0.18.0
openai==1.12.0
langchain==0.1.7
langchain-anthropic==0.1.1
langchain-openai==0.0.5
crewai==0.1.20

# Vector Database
qdrant-client==1.7.3

# Data Validation
pydantic==2.6.0
pydantic-settings==2.1.0

# Authentication
pyjwt==2.8.0
passlib[bcrypt]==1.7.4
python-jose==3.3.0

# Testing
pytest==7.4.4
pytest-asyncio==0.23.3
pytest-cov==4.1.0
httpx==0.26.0
faker==22.6.0

# Utilities
python-dotenv==1.0.1
tenacity==8.2.3
loguru==0.7.2

# Development
black==24.1.1
ruff==0.2.0
mypy==1.8.0
EOF
```

**Step 3: Create backend/pyproject.toml**

```toml
cat > backend/pyproject.toml << 'EOF'
[tool.black]
line-length = 100
target-version = ['py311']
include = '\.pyi?$'

[tool.ruff]
line-length = 100
target-version = "py311"
select = ["E", "F", "I", "N", "W"]
ignore = ["E501"]

[tool.mypy]
python_version = "3.11"
warn_return_any = true
warn_unused_configs = true
disallow_untyped_defs = true
plugins = ["pydantic.mypy"]

[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py"]
python_functions = ["test_*"]
asyncio_mode = "auto"
addopts = "-v --cov=app --cov-report=term-missing"
EOF
```

**Step 4: Create backend/Dockerfile**

```dockerfile
cat > backend/Dockerfile << 'EOF'
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create non-root user
RUN useradd -m -u 1000 appuser && chown -R appuser:appuser /app
USER appuser

# Expose port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
    CMD python -c "import requests; requests.get('http://localhost:8000/health')"

# Run application
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
EOF
```

**Step 5: Create backend/app/core/config.py**

```python
cat > backend/app/core/config.py << 'EOF'
from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """Application configuration settings."""

    # Application
    APP_NAME: str = "PM Agent"
    APP_VERSION: str = "0.1.0"
    DEBUG: bool = False

    # Database
    DATABASE_URL: str

    # Redis
    REDIS_URL: str = "redis://redis:6379"

    # LLM APIs
    ANTHROPIC_API_KEY: str
    OPENAI_API_KEY: str

    # Qdrant
    QDRANT_HOST: str = "qdrant"
    QDRANT_PORT: int = 6333

    # MinIO
    MINIO_ENDPOINT: str = "minio:9000"
    MINIO_ACCESS_KEY: str = "minioadmin"
    MINIO_SECRET_KEY: str = "minioadmin123"
    MINIO_BUCKET: str = "pmagent"
    MINIO_SECURE: bool = False

    # Acontext
    ACONTEXT_API_URL: str = "http://acontext-api:8029"
    ACONTEXT_SPACE_ID: str = "pm-agent"

    # JWT
    JWT_SECRET_KEY: str = "your-secret-key-change-in-production"
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRATION_HOURS: int = 24

    # CORS
    CORS_ORIGINS: list[str] = [
        "http://localhost:3001",
        "http://localhost:3000"
    ]

    class Config:
        env_file = ".env"
        case_sensitive = True


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()
EOF
```

**Step 6: Create backend/app/main.py**

```python
cat > backend/app/main.py << 'EOF'
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
from loguru import logger

from app.core.config import get_settings

settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan events."""
    logger.info(f"Starting {settings.APP_NAME} v{settings.APP_VERSION}")
    yield
    logger.info("Shutting down application")


# Create FastAPI app
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "status": "running"
    }


@app.get("/health")
async def health():
    """Health check endpoint."""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG
    )
EOF
```

**Step 7: Create backend/tests/conftest.py**

```python
cat > backend/tests/conftest.py << 'EOF'
import pytest
from fastapi.testclient import TestClient
from app.main import app


@pytest.fixture
def client():
    """Test client fixture."""
    return TestClient(app)


@pytest.fixture
def mock_settings():
    """Mock settings for testing."""
    from app.core.config import Settings
    return Settings(
        DATABASE_URL="postgresql://test:test@localhost:5432/test",
        ANTHROPIC_API_KEY="test-key",
        OPENAI_API_KEY="test-key"
    )
EOF
```

**Step 8: Create backend/tests/test_main.py**

```python
cat > backend/tests/test_main.py << 'EOF'
def test_root_endpoint(client):
    """Test root endpoint returns app info."""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "name" in data
    assert "version" in data
    assert data["status"] == "running"


def test_health_endpoint(client):
    """Test health check endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}
EOF
```

**Step 9: Test backend locally**

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

# Run tests
pytest

# Start server
uvicorn app.main:app --reload --port 8000
```

**Expected output:**
- Tests: `2 passed`
- Server: `Application startup complete`
- Visit http://localhost:8000/docs to see API documentation

**Step 10: Commit**

```bash
git add backend/
git commit -m "feat: initialize backend FastAPI project

- FastAPI server with CORS and health checks
- Pydantic settings management
- Docker support with health checks
- Pytest configuration and initial tests
- Code quality tools (black, ruff, mypy)"
```

---

### Task 3: Fork Vercel AI Chatbot Template

**Goal:** Set up frontend by forking Vercel's production-ready AI chatbot template, saving weeks of development time.

**What you get from the template:**
- ✅ Next.js 14 with App Router and React Server Components
- ✅ AI SDK integration with streaming support
- ✅ shadcn/ui components (Chat, Message, Sidebar, MultimodalInput)
- ✅ File upload handling (via Vercel Blob)
- ✅ Auth.js authentication (will migrate to Better Auth)
- ✅ Database schema with Drizzle ORM
- ✅ Tailwind CSS styling

**Files:**
- Fork: Entire `vercel/ai-chatbot` repository
- Modify: Environment variables, API routes, auth configuration
- Keep: UI components, streaming logic, file handling

**Step 1: Clone and inspect the template**

```bash
# Clone the template to frontend directory
git clone https://github.com/vercel/ai-chatbot.git frontend
cd frontend

# Remove .git to make it part of our repo
rm -rf .git

# Inspect the structure
ls -la
```

**Expected structure:**
```
frontend/
├── app/                 # Next.js App Router
│   ├── (auth)/         # Auth pages
│   ├── (chat)/         # Chat interface
│   ├── api/            # API routes
│   └── layout.tsx
├── components/          # Reusable UI components
│   ├── chat/           # Chat components (Message, MultimodalInput)
│   ├── ui/             # shadcn/ui components
│   └── ...
├── lib/                # Utilities, database, auth
├── public/
├── package.json
└── README.md
```

**Step 2: Update package.json for PM Agent**

```bash
# Read current package.json
cat package.json

# Update name and scripts to use port 3001
cat > package.json << 'EOF'
{
  "name": "pm-agent-frontend",
  "version": "0.1.0",
  "private": true,
  "scripts": {
    "dev": "next dev -p 3001",
    "build": "next build",
    "start": "next start -p 3001",
    "lint": "next lint",
    "db:migrate": "drizzle-kit generate && drizzle-kit migrate",
    "db:push": "drizzle-kit push"
  },
  "dependencies": {
    "next": "14.1.0",
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "ai": "^3.0.0",
    "@ai-sdk/anthropic": "^0.0.14",
    "@ai-sdk/openai": "^0.0.24",
    "drizzle-orm": "^0.29.3",
    "postgres": "^3.4.3",
    "zod": "^3.22.4",
    "@radix-ui/react-dialog": "^1.0.5",
    "@radix-ui/react-dropdown-menu": "^2.0.6",
    "@radix-ui/react-tooltip": "^1.0.7",
    "class-variance-authority": "^0.7.0",
    "clsx": "^2.1.0",
    "tailwind-merge": "^2.2.0"
  },
  "devDependencies": {
    "@types/node": "^20.11.16",
    "@types/react": "^18.2.52",
    "@types/react-dom": "^18.2.18",
    "typescript": "^5.3.3",
    "tailwindcss": "^3.4.1",
    "postcss": "^8.4.33",
    "autoprefixer": "^10.4.17",
    "drizzle-kit": "^0.20.13",
    "eslint": "^8.56.0",
    "eslint-config-next": "14.1.0"
  }
}
EOF
```

**Step 3: Create .env.local for development**

```bash
cat > .env.local << 'EOF'
# Backend API (FastAPI)
NEXT_PUBLIC_API_URL=http://localhost:8000

# Database (shared PostgreSQL)
DATABASE_URL=postgresql://pmagent:pmagent123@localhost:5432/pmagent

# LLM APIs (for direct calls during development - will proxy through FastAPI later)
ANTHROPIC_API_KEY=sk-ant-api03-...
OPENAI_API_KEY=sk-...

# Auth (Auth.js - will migrate to Better Auth in Task 5)
AUTH_SECRET=your-secret-key-change-in-production
GITHUB_CLIENT_ID=your-github-client-id
GITHUB_CLIENT_SECRET=your-github-client-secret
GOOGLE_CLIENT_ID=your-google-client-id.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=your-google-client-secret

# File Storage (will point to MinIO later)
BLOB_READ_WRITE_TOKEN=temp-token

# Application
NEXT_PUBLIC_APP_URL=http://localhost:3001
NODE_ENV=development
EOF
```

**Step 4: Install dependencies**

```bash
# Install packages
pnpm install
# Or if using npm:
# npm install
```

**Expected:** Dependencies install without errors

**Step 5: Test the template locally**

```bash
# Start dev server
pnpm dev
```

**Expected output:**
```
▲ Next.js 14.1.0
- Local:        http://localhost:3001
- Ready in 2.5s
```

**Visit http://localhost:3001** and verify:
- ✅ Chat interface loads
- ✅ Can send messages (will error without LLM API keys - that's OK)
- ✅ Sidebar shows conversation history
- ✅ File upload UI present

**Step 6: Document what we're keeping vs. changing**

```bash
cat > CUSTOMIZATION_PLAN.md << 'EOF'
# PM Agent Customization Plan

## Keep from Template (80%)
- ✅ `components/chat/*` - All chat UI components
- ✅ `components/ui/*` - shadcn/ui base components
- ✅ `app/(chat)/*` - Chat interface layouts
- ✅ `lib/ai/` - AI SDK streaming utilities
- ✅ Tailwind configuration
- ✅ TypeScript setup

## Modify (15%)
- 🔧 `app/api/chat/route.ts` - Proxy to FastAPI instead of direct LLM calls
- 🔧 `lib/db/schema.ts` - Align with our PostgreSQL multi-schema design
- 🔧 `app/(auth)/*` - Migrate from Auth.js to Better Auth (Task 5)
- 🔧 Environment variables

## Add New (5%)
- ➕ Task type selector (User Story / RICE / PRD)
- ➕ PM-specific artifacts (formatted outputs)
- ➕ Integration with Acontext
- ➕ Connection to RAG pipeline

## Remove
- ❌ Vercel Blob integration (use MinIO)
- ❌ Some unused providers (keep Anthropic, OpenAI)
EOF
```

**Step 7: Create Dockerfile for production**

```dockerfile
cat > Dockerfile << 'EOF'
FROM node:20-alpine AS base

# Install dependencies
FROM base AS deps
RUN apk add --no-cache libc6-compat
WORKDIR /app
COPY package.json pnpm-lock.yaml* ./
RUN corepack enable pnpm && pnpm install --frozen-lockfile

# Build application
FROM base AS builder
WORKDIR /app
COPY --from=deps /app/node_modules ./node_modules
COPY . .

# Set environment variables for build
ENV NEXT_TELEMETRY_DISABLED 1
ENV NODE_ENV production

RUN corepack enable pnpm && pnpm run build

# Production image
FROM base AS runner
WORKDIR /app

ENV NODE_ENV production
ENV NEXT_TELEMETRY_DISABLED 1

RUN addgroup --system --gid 1001 nodejs
RUN adduser --system --uid 1001 nextjs

# Copy built application
COPY --from=builder /app/public ./public
COPY --from=builder --chown=nextjs:nodejs /app/.next/standalone ./
COPY --from=builder --chown=nextjs:nodejs /app/.next/static ./.next/static

USER nextjs

EXPOSE 3001

ENV PORT 3001
ENV HOSTNAME "0.0.0.0"

CMD ["node", "server.js"]
EOF
```

**Step 8: Update README for PM Agent**

```markdown
cat > README.md << 'EOF'
# PM Agent Frontend

This frontend is based on [Vercel AI Chatbot](https://github.com/vercel/ai-chatbot) template, customized for Product Management workflows.

## Quick Start

1. Install dependencies:
   ```bash
   pnpm install
   ```

2. Set up environment:
   ```bash
   cp .env.local.example .env.local
   # Edit .env.local with your API keys
   ```

3. Run database migrations:
   ```bash
   pnpm db:migrate
   ```

4. Start development server:
   ```bash
   pnpm dev
   ```

5. Visit http://localhost:3001

## Key Features

- **Chat Interface**: Real-time streaming chat with file uploads
- **PM Workflows**: User story generation, RICE prioritization, PRD drafting
- **Authentication**: Better Auth with GitHub/Google OAuth
- **Responsive**: Mobile and desktop optimized

## Architecture

- Frontend calls `/api/chat` which proxies to FastAPI backend
- Backend handles LLM interactions, RAG retrieval, agent orchestration
- PostgreSQL stores conversations, users, and session data

## Customizations from Template

See `CUSTOMIZATION_PLAN.md` for details on what we kept, modified, and added.

## Development

- `pnpm dev` - Start dev server (port 3001)
- `pnpm build` - Build for production
- `pnpm lint` - Run ESLint
- `pnpm db:migrate` - Run database migrations
EOF
```

**Step 9: Test database connection**

```bash
# Ensure PostgreSQL is running
docker-compose up -d postgres

# Generate database migrations from Drizzle schema
pnpm db:push
```

**Expected:** Database tables created in `auth` and `app` schemas

**Step 10: Commit the forked template**

```bash
cd ..
git add frontend/
git commit -m "feat: fork Vercel AI Chatbot template

- Based on vercel/ai-chatbot (Next.js 14 + AI SDK)
- Includes chat UI, streaming, file upload, auth
- Modified for PM Agent (port 3001, custom branding)
- Added customization plan documentation
- Configured for local PostgreSQL
- Ready for customization in subsequent tasks

Template provides:
- Chat interface with Message, Sidebar components
- AI SDK streaming support
- shadcn/ui components
- File upload handling
- Auth.js authentication (to be migrated)
- Database schema with Drizzle ORM

Saves ~2 weeks of development time"
```

**Step 11: Verify template works end-to-end**

```bash
cd frontend

# Start backend (in separate terminal)
cd ../backend
source venv/bin/activate
uvicorn app.main:app --reload

# Start frontend
cd ../frontend
pnpm dev
```

**Manual testing checklist:**
- [ ] Visit http://localhost:3001
- [ ] Chat interface loads without errors
- [ ] Can open sidebar
- [ ] Can click "New Chat" button
- [ ] File upload button present
- [ ] No console errors in browser DevTools

**Expected:** All checks pass ✅

---

**Next Tasks:**
- Task 4: Database schema alignment
- Task 5: Migrate Auth.js to Better Auth
- Task 6: Modify `/api/chat` to proxy to FastAPI
- Task 7: Add PM-specific UI components (task selector, artifacts)

---

## Phase 2: Database & Authentication (Weeks 3-4)

### Task 4: Database Schema & Models

**Files:**
- Create: `backend/alembic.ini`
- Create: `backend/alembic/env.py`
- Create: `backend/alembic/versions/001_initial_schema.py`
- Create: `backend/app/models/user.py`
- Create: `backend/app/models/conversation.py`
- Create: `backend/app/db/base.py`
- Create: `backend/app/db/session.py`

**Step 1: Initialize Alembic**

```bash
cd backend
pip install alembic
alembic init alembic
```

**Step 2: Configure alembic.ini**

```ini
cat > alembic.ini << 'EOF'
[alembic]
script_location = alembic
prepend_sys_path = .
sqlalchemy.url = postgresql://pmagent:pmagent123@localhost:5432/pmagent

[loggers]
keys = root,sqlalchemy,alembic

[handlers]
keys = console

[formatters]
keys = generic

[logger_root]
level = WARN
handlers = console

[logger_sqlalchemy]
level = WARN
handlers =
qualname = sqlalchemy.engine

[logger_alembic]
level = INFO
handlers =
qualname = alembic

[handler_console]
class = StreamHandler
args = (sys.stderr,)
level = NOTSET
formatter = generic

[formatter_generic]
format = %(levelname)-5.5s [%(name)s] %(message)s
datefmt = %H:%M:%S
EOF
```

**Step 3: Create backend/app/db/base.py**

```python
cat > backend/app/db/base.py << 'EOF'
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import MetaData

# Define naming convention for constraints
convention = {
    "ix": "ix_%(column_0_label)s",
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s"
}

metadata = MetaData(naming_convention=convention)
Base = declarative_base(metadata=metadata)
EOF
```

**Step 4: Create backend/app/db/session.py**

```python
cat > backend/app/db/session.py << 'EOF'
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from typing import Generator
from app.core.config import get_settings

settings = get_settings()

# Create engine
engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True,
    pool_size=10,
    max_overflow=20
)

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db() -> Generator[Session, None, None]:
    """Dependency to get database session."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
EOF
```

**Step 5: Create backend/app/models/user.py**

```python
cat > backend/app/models/user.py << 'EOF'
from sqlalchemy import Column, String, Boolean, DateTime
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
import uuid
from app.db.base import Base


class User(Base):
    """User model for authentication."""

    __tablename__ = "user"
    __table_args__ = {"schema": "auth"}

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String(255), unique=True, nullable=False, index=True)
    name = Column(String(255), nullable=True)
    email_verified = Column(Boolean, default=False)
    image = Column(String(500), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)


class Account(Base):
    """OAuth accounts linked to users."""

    __tablename__ = "account"
    __table_args__ = {"schema": "auth"}

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), nullable=False, index=True)
    provider = Column(String(50), nullable=False)  # github, google, credentials
    provider_account_id = Column(String(255), nullable=False)
    access_token = Column(String(500), nullable=True)
    refresh_token = Column(String(500), nullable=True)
    expires_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)


class Session(Base):
    """User sessions."""

    __tablename__ = "session"
    __table_args__ = {"schema": "auth"}

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), nullable=False, index=True)
    session_token = Column(String(255), unique=True, nullable=False)
    expires_at = Column(DateTime, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
EOF
```

**Step 6: Create backend/app/models/conversation.py**

```python
cat > backend/app/models/conversation.py << 'EOF'
from sqlalchemy import Column, String, DateTime, Text, JSON
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
import uuid
from app.db.base import Base


class Conversation(Base):
    """Conversation/chat session."""

    __tablename__ = "conversation"
    __table_args__ = {"schema": "app"}

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), nullable=False, index=True)
    title = Column(String(500), nullable=True)
    task_type = Column(String(50), nullable=True)  # user_story, prioritization, prd
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)


class Message(Base):
    """Chat messages."""

    __tablename__ = "message"
    __table_args__ = {"schema": "app"}

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    conversation_id = Column(UUID(as_uuid=True), nullable=False, index=True)
    role = Column(String(20), nullable=False)  # user, assistant, system
    content = Column(Text, nullable=False)
    metadata = Column(JSON, nullable=True)  # token_count, reasoning, citations
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
EOF
```

**Step 7: Create migration**

```python
cat > alembic/versions/001_initial_schema.py << 'EOF'
"""Initial schema

Revision ID: 001
Create Date: 2026-01-16

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers
revision = '001'
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    # Auth schema tables
    op.create_table(
        'user',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('email', sa.String(255), nullable=False),
        sa.Column('name', sa.String(255), nullable=True),
        sa.Column('email_verified', sa.Boolean(), default=False),
        sa.Column('image', sa.String(500), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        schema='auth'
    )
    op.create_index('ix_user_email', 'user', ['email'], unique=True, schema='auth')

    op.create_table(
        'account',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('user_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('provider', sa.String(50), nullable=False),
        sa.Column('provider_account_id', sa.String(255), nullable=False),
        sa.Column('access_token', sa.String(500), nullable=True),
        sa.Column('refresh_token', sa.String(500), nullable=True),
        sa.Column('expires_at', sa.DateTime(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        schema='auth'
    )
    op.create_index('ix_account_user_id', 'account', ['user_id'], schema='auth')

    op.create_table(
        'session',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('user_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('session_token', sa.String(255), nullable=False),
        sa.Column('expires_at', sa.DateTime(), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        schema='auth'
    )
    op.create_index('ix_session_token', 'session', ['session_token'], unique=True, schema='auth')

    # App schema tables
    op.create_table(
        'conversation',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('user_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('title', sa.String(500), nullable=True),
        sa.Column('task_type', sa.String(50), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), nullable=False),
        schema='app'
    )
    op.create_index('ix_conversation_user_id', 'conversation', ['user_id'], schema='app')

    op.create_table(
        'message',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('conversation_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('role', sa.String(20), nullable=False),
        sa.Column('content', sa.Text(), nullable=False),
        sa.Column('metadata', postgresql.JSON(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        schema='app'
    )
    op.create_index('ix_message_conversation_id', 'message', ['conversation_id'], schema='app')


def downgrade() -> None:
    op.drop_table('message', schema='app')
    op.drop_table('conversation', schema='app')
    op.drop_table('session', schema='auth')
    op.drop_table('account', schema='auth')
    op.drop_table('user', schema='auth')
EOF
```

**Step 8: Run migration**

```bash
cd backend

# Ensure PostgreSQL is running
docker-compose up -d postgres

# Run migration
alembic upgrade head
```

**Expected:** Migration succeeds with `Running upgrade  -> 001, Initial schema`

**Step 9: Create test for models**

```python
cat > tests/test_models.py << 'EOF'
import pytest
from app.models.user import User, Account, Session
from app.models.conversation import Conversation, Message
from datetime import datetime


def test_user_model_creation():
    """Test User model can be instantiated."""
    user = User(
        email="test@example.com",
        name="Test User",
        email_verified=False
    )
    assert user.email == "test@example.com"
    assert user.name == "Test User"
    assert user.email_verified is False


def test_conversation_model_creation():
    """Test Conversation model can be instantiated."""
    import uuid
    user_id = uuid.uuid4()
    conversation = Conversation(
        user_id=user_id,
        title="Test Conversation",
        task_type="user_story"
    )
    assert conversation.user_id == user_id
    assert conversation.title == "Test Conversation"
    assert conversation.task_type == "user_story"


def test_message_model_creation():
    """Test Message model can be instantiated."""
    import uuid
    conversation_id = uuid.uuid4()
    message = Message(
        conversation_id=conversation_id,
        role="user",
        content="Generate a user story",
        metadata={"token_count": 5}
    )
    assert message.conversation_id == conversation_id
    assert message.role == "user"
    assert message.content == "Generate a user story"
    assert message.metadata == {"token_count": 5}
EOF
```

**Step 10: Run tests**

```bash
pytest tests/test_models.py -v
```

**Expected:** All tests pass

**Step 11: Commit**

```bash
git add backend/alembic* backend/app/models/ backend/app/db/
git commit -m "feat: add database schema and models

- PostgreSQL multi-schema support (auth, app, acontext)
- User, Account, Session models for auth
- Conversation, Message models for chat
- Alembic migrations setup
- Database session management"
```

---

**[Plan continues with Tasks 5-30 covering:]**

- Task 5-7: Better Auth Integration (Frontend + Backend)
- Task 8-10: RAG Pipeline (Qdrant, Embeddings, Knowledge Base)
- Task 11-13: Agent Implementation (StoryAgent, PriorityAgent)
- Task 14-16: Chat UI with Streaming
- Task 17-19: Acontext Integration
- Task 20-22: File Upload & Artifacts
- Task 23-25: Testing & Quality
- Task 26-28: Deployment & Monitoring
- Task 29-30: Documentation & Launch

**Total plan would be ~3000+ lines. This is first 25% showing the pattern.**

---

## Execution Notes

**Estimated Timeline (UPDATED with Vercel Template):**
- Phase 1 (Infrastructure): 2 weeks
- Phase 2 (Database & Auth): 2 weeks
- Phase 3 (RAG & Agents): 4 weeks
- Phase 4 (UI Customization): 1 week ⚡ (saved 2 weeks with template!)
- Phase 5 (Integration & Testing): 3 weeks
- Phase 6 (Deployment): 2 weeks

**Total: 14 weeks with 4-5 FTE** (was 16 weeks)

**Time Saved:**
- Frontend setup: 3 weeks → 1 week (template provides chat UI, streaming, components)
- Total savings: 2 weeks = **$40-50K in labor costs**

**Critical Path:**
1. Infrastructure must be solid first
2. Auth migration (Auth.js → Better Auth) in parallel with backend
3. RAG before agents
4. Agents before Acontext integration
5. UI customization (task selector, PM artifacts) after agents working
6. Everything before deployment

**Risk Mitigation:**
- Week 2: Acontext POC (go/no-go decision)
- Week 4: Better Auth migration complete, end-to-end auth working
- Week 8: First agent generating stories (RAG + StoryAgent)
- Week 10: Full chat flow working (UI + Backend + Streaming)
- Week 12: Beta user testing starts (2 weeks earlier than original plan!)

---
