import contextvars
from typing import Optional

# Context variable to store request_id across the application
request_id_context = contextvars.ContextVar('request_id', default=None)


def get_current_request_id() -> Optional[str]:
    """Get the current request ID from context"""
    return request_id_context.get()


def set_current_request_id(request_id: str) -> None:
    """Set the current request ID in context"""
    request_id_context.set(request_id)


def clear_current_request_id() -> None:
    """Clear the current request ID from context"""
    request_id_context.set(None)
