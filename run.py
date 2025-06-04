from flask import Flask

from app.api.v1.commands import init_commands
from app.api.v1.ideas import init_ideas
from app.web.home import init_home
from config import Config
from app.extensions import api, register_response_handlers, register_auth_to_swagger


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    api.init_app(app)
    init_home(app)
    register_auth_to_swagger()
    register_response_handlers(app)
    init_commands(api)
    init_ideas(api)

    return app


if __name__ == "__main__":
    create_app().run()
