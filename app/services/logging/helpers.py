from typing import Any
from app.services.logging.request_context import get_current_request_id


def log_ai_call(model: str, prompt: Any, response: str, input_tokens: int, output_tokens: int, cost: float) -> None:
    request_id = get_current_request_id()
    if not request_id:
        return

    from app.services.logging import request_logger

    request_logger.add_ai_call(
        request_id=request_id,
        model=model,
        prompt=prompt,
        response=response,
        input_tokens=input_tokens,
        output_tokens=output_tokens,
        cost=cost,
    )
