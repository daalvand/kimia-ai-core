from flask import Flask
from config import Config
from app.extensions import api, register_response_handlers, register_auth_to_swagger
from app.api.v1.embeddings import init_embeddings

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    api.init_app(app)
    register_auth_to_swagger()
    register_response_handlers(app)
    init_embeddings(api)

    return app

if __name__ == "__main__":
    create_app().run()
