from http import HTTPStatus


def success_response(data, meta=None):
    return {"meta": meta or {}, "data": data}


def error_response(message: str, errors: dict = None, code: int = None):
    return {"message": message, "errors": errors or [], "code": code}
