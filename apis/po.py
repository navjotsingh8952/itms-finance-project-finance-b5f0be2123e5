from flask import Blueprint, request
from utils import get_table_data, get_column_name
import models

purchase_order_api = Blueprint(
    "purchase_order", __name__, template_folder="templates", url_prefix="/po"
)


@purchase_order_api.route("/requisition/headers/data", methods=["GET", "POST"])
def get_po_requisition_headers_data():
    model = models.po_requisition_headers
    start = request.form.get("start", type=int)
    draw = request.form.get("draw", type=int)
    length = request.form.get("length", type=int)
    return get_table_data(model, start, length, draw)


@purchase_order_api.route("/requisition/headers/meta", methods=["GET"])
def get_po_requisition_headers_meta():
    model = models.po_requisition_headers
    return get_column_name(model)


@purchase_order_api.route("/requisition/lines/data", methods=["GET", "POST"])
def get_po_requisition_lines_data():
    model = models.po_requisition_lines
    start = request.form.get("start", type=int)
    draw = request.form.get("draw", type=int)
    length = request.form.get("length", type=int)
    return get_table_data(model, start, length, draw)


@purchase_order_api.route("/requisition/lines/meta", methods=["GET"])
def get_po_requisition_lines_meta():
    return get_column_name(models.po_requisition_lines)


@purchase_order_api.route("/requisition/action/history/data", methods=["GET", "POST"])
def get_po_requisition_action_history_data():
    model = models.po_requisition_action_history
    start = request.form.get("start", type=int)
    draw = request.form.get("draw", type=int)
    length = request.form.get("length", type=int)
    return get_table_data(model, start, length, draw)


@purchase_order_api.route("/requisition/action/history/meta", methods=["GET"])
def get_po_requisition_action_history_meta():
    return get_column_name(models.po_requisition_action_history)


@purchase_order_api.route("/requisition/attachments/data", methods=["GET", "POST"])
def get_po_requisition_attachments_data():
    model = models.po_requisition_attachments
    start = request.form.get("start", type=int)
    length = request.form.get("length", type=int)
    draw = request.form.get("draw", type=int)
    return get_table_data(model, start, length, draw)


@purchase_order_api.route("/requisition/attachments/meta", methods=["GET"])
def get_po_requisition_attachments_meta():
    return get_column_name(models.po_requisition_attachments)


@purchase_order_api.route("/headers/data", methods=["GET", "POST"])
def get_po_headers_data():
    model = models.po_headers
    start = request.form.get("start", type=int)
    length = request.form.get("length", type=int)
    draw = request.form.get("draw", type=int)
    return get_table_data(model, start, length, draw)


@purchase_order_api.route("/headers/meta", methods=["GET"])
def get_po_headers_meta():
    return get_column_name(models.po_headers)


@purchase_order_api.route("/lines/data", methods=["GET", "POST"])
def get_po_lines_data():
    model = models.po_lines
    start = request.form.get("start", type=int)
    draw = request.form.get("draw", type=int)
    length = request.form.get("length", type=int)
    return get_table_data(model, start, length, draw)


@purchase_order_api.route("/lines/meta", methods=["GET"])
def get_po_lines_meta():
    return get_column_name(models.po_lines)


@purchase_order_api.route("/action/history/data", methods=["GET", "POST"])
def get_po_action_history_data():
    model = models.po_action_history
    start = request.form.get("start", type=int)
    draw = request.form.get("draw", type=int)
    length = request.form.get("length", type=int)
    return get_table_data(model, start, length, draw)


@purchase_order_api.route("/action/history/meta", methods=["GET"])
def get_po_action_history_meta():
    return get_column_name(models.po_action_history)


@purchase_order_api.route("/attachments/data", methods=["GET", "POST"])
def get_po_attachments_data():
    model = models.po_attachments
    start = request.form.get("start", type=int)
    length = request.form.get("length", type=int)
    draw = request.form.get("draw", type=int)
    return get_table_data(model, start, length, draw)


@purchase_order_api.route("/attachments/meta", methods=["GET"])
def get_po_attachments_meta():
    return get_column_name(models.po_attachments)
