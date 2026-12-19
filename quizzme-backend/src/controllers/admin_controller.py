from flask import Blueprint, Response

import db

bp = Blueprint("admin", __name__)


@bp.route("/rebuild-db", methods=["POST"])
def rebuild():
    db.rebuild_db()
    return Response("Ok", status=200, mimetype="text/plain")
