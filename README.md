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
   docker compose up -d postgres redis qdrant minio rabbitmq
   ```
5. Verify services are healthy:
   ```bash
   docker compose ps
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
