from flask import Blueprint, redirect, Flask

bp = Blueprint("home", __name__)


@bp.route("/", methods=["GET"])
def get():
    return redirect(location="/docs")


def init_home(app: Flask):
    app.register_blueprint(bp)
