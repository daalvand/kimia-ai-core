from flask import Flask

from app.api.v1.commands import init_commands
from app.web.home import init_home
from config import Config
from app.extensions import api, register_response_handlers, register_auth_to_swagger
from app.api.v1.embeddings import init_embeddings


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    api.init_app(app)
    init_home(app)
    init_commands(api)
    register_auth_to_swagger()
    register_response_handlers(app)
    init_embeddings(api)

    return app


if __name__ == "__main__":
    create_app().run()
