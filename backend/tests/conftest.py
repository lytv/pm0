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
