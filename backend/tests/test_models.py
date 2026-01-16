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
        message_metadata={"token_count": 5}
    )
    assert message.conversation_id == conversation_id
    assert message.role == "user"
    assert message.content == "Generate a user story"
    assert message.message_metadata == {"token_count": 5}
