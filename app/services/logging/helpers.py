from typing import Any, Dict, Optional
from app.services.logging.request_context import get_current_request_id


def log_ai_call(
    model: str,
    prompt: Any,
    response: str,
    input_tokens: int,
    output_tokens: int,
    cost: float,
    **prompt_vars: Any
) -> None:
    """Helper function to log AI calls with formatted prompts"""
    request_id = get_current_request_id()
    if not request_id:
        return
    
    from app.services.logging import request_logger
    
    if hasattr(prompt, 'format_prompt'):
        try:
            formatted_prompt = prompt.format_prompt(**prompt_vars).to_string()
        except:
            formatted_prompt = str(prompt)
    else:
        formatted_prompt = str(prompt)
    
    request_logger.add_ai_call(
        request_id=request_id,
        model=model,
        prompt=formatted_prompt,
        response=response,
        input_tokens=input_tokens,
        output_tokens=output_tokens,
        cost=cost
    )
