from typing import Iterator, List, Dict, Any
from anthropic import Anthropic
from app.core.config import get_settings
from loguru import logger


def stream_chat_response(
    messages: List[Dict[str, str]],
    model: str = "claude-sonnet-4-20250514",
    user_id: str = None
) -> Iterator[str]:
    """
    Stream chat response from Claude API.

    Args:
        messages: List of message dicts with 'role' and 'content'
        model: Model identifier
        user_id: User ID for tracking

    Yields:
        Streaming response chunks
    """
    settings = get_settings()

    client = Anthropic(api_key=settings.ANTHROPIC_API_KEY)

    try:
        # Convert messages to Anthropic format
        anthropic_messages = []
        system_prompt = None

        for msg in messages:
            if msg["role"] == "system":
                system_prompt = msg["content"]
            else:
                anthropic_messages.append({
                    "role": msg["role"],
                    "content": msg["content"]
                })

        # Make the API call
        response = client.messages.stream(
            model=model,
            max_tokens=4096,
            messages=anthropic_messages,
            system=system_prompt,
        )

        # Yield chunks as they arrive
        for chunk in response:
            if chunk.type == "content_block_delta":
                if chunk.delta.type == "text_delta":
                    yield chunk.delta.text

    except Exception as e:
        logger.error(f"Error in chat response: {e}")
        yield f"\n\nError: {str(e)}"
