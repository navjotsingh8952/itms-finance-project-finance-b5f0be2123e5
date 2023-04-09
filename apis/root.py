import io
from flask import Blueprint, render_template, send_file
import sqlalchemy.orm
# from app import db
# import login_required
import models

root = Blueprint("index", __name__, template_folder="templates")


# session: sqlalchemy.orm.Session = db.session

#
# @root.before_request
# @login_required
# def before_request():
#     pass


@root.route("/")
def index():
    return render_template("index.html")


@root.route("/meta-table")
def meta_table():
    # query = session.query(models.app_metadata)
    # data = [dict(row) for row in query.all()]
    return {"data": "data"}


@root.route("/404")
def error():
    return render_template("404.html")


@root.route("/download/attachment/<int:id>", methods=["GET"])
def generate_attachment(id: int):
    # query = session.query(models.fnd_lob).filter_by(file_id=id).first()
    data = {}  # dict(query)
    file = io.BytesIO(data["file_data"])
    file.seek(0)
    return send_file(file, as_attachment=True, download_name=data["file_name"])
