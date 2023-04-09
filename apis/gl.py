from flask import Blueprint, render_template, request
from utils import get_table_data, get_column_name, get_table_sort
# from app import login_required
import models

general_ledger_api = Blueprint(
    "general-ledger", __name__, template_folder="templates", url_prefix="/gl/journal"
)


#
# @general_ledger_api.before_request
# @login_required
# def before_request():
#     pass


@general_ledger_api.route("/", methods=["GET"])
def general_ledger():
    page_name = "General Ledger"
    # column_name = get_column_name(models.general_ledger)
    from temp import meta_data
    column_name = meta_data
    return render_template(
        "general_ledger.html", page_name=page_name, columns=column_name
    )


@general_ledger_api.route("/data", methods=["POST"])
def general_ledger_data():
    # model = models.general_ledger
    columns = request.form.getlist("columns[]")
    search = request.form.getlist("search[]")
    start = request.form.get("start", type=int)
    draw = request.form.get("draw", type=int)
    length = request.form.get("length", type=int)
    print("-->",request.form)

    from temp import data
    return data
    # return get_table_data(request, model, columns, search, start, length, draw)
