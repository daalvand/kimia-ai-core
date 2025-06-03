import logging
from flask import Flask, request
from flask_cors import CORS
from flask_smorest import Api
from werkzeug.exceptions import HTTPException
from app.exceptions.errors import APIError
from app.utils.response import error_response

api = Api()


def register_response_handlers(app: Flask):
    CORS(app)

    @app.errorhandler(Exception)
    def handle_exception(err):
        if isinstance(err, APIError):
            return err.to_response(), err.status_code
        if isinstance(err, HTTPException):
            return error_response(message=err.description), err.code

        logging.exception(
            "Unhandled Exception: %s\nRequest: %s %s\nHeaders: %s\nBody: %s",
            err,
            request.method,
            request.path,
            dict(request.headers),
            request.get_data(as_text=True),
        )
        return error_response(message="An unexpected error occurred."), 500


def register_auth_to_swagger():
    api.spec.components.security_scheme(
        "ApiKeyAuth", {"type": "apiKey", "in": "header", "name": "X-API-KEY"}
    )
    api.spec.options["security"] = [{"ApiKeyAuth": []}]
