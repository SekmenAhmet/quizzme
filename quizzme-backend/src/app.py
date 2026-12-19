from flask import Flask
from flask_cors import CORS

import db
from config import config
from controllers import (
    admin_controller,
)


def create_app():
    app = Flask(__name__)
    CORS(app, resources={r"/*": {"origins": config["CORS_ORIGIN"]}})
    app.teardown_appcontext(db.close_db)
    db.init_db()
    for module in (admin_controller,):
        app.register_blueprint(module.bp)
    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=config["PORT"])
