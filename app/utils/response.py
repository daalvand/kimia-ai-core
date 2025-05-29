from typing import Any, Dict, Tuple


def success_response(data, meta=None, http_status_code: int = 200):
    return {"meta": meta or {}, "data": data}, http_status_code

# def success_response(data, meta=None, http_status_code: int = 200) -> Tuple[Dict[str, Any], int]:
#     return {"meta": meta or {}, "data": data}, http_status_code


def error_response(message: str, errors: dict = None, code: int = None, http_status_code: int = 400) -> Tuple[Dict[str, Any], int]:
    return {"message": message, "errors": errors or [], "code": code}, http_status_code
