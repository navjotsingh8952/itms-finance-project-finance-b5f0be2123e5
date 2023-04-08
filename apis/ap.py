from flask import Blueprint, request
from utils import get_table_data, get_column_name
import models

account_purchasable_api = Blueprint(
    "account_purchasable", __name__, template_folder="templates", url_prefix="/ap"
)


@account_purchasable_api.route("/invoice/attachments/data", methods=["GET", "POST"])
def get_ap_invoice_attachments_data():
    model = models.ap_invoice_attachments
    start = request.form.get("start", type=int)
    length = request.form.get("length", type=int)
    draw = request.form.get("draw", type=int)
    return get_table_data(model, start, length, draw)


@account_purchasable_api.route("/invoice/attachments/meta", methods=["GET"])
def get_ap_invoice_attachments_meta():
    return get_column_name(models.ap_invoice_attachments)


@account_purchasable_api.route("/invoices/data", methods=["GET", "POST"])
def get_ap_invoices_data():
    model = models.ap_invoices
    start = request.form.get("start", type=int)
    length = request.form.get("length", type=int)
    draw = request.form.get("draw", type=int)
    return get_table_data(model, start, length, draw)


@account_purchasable_api.route("/invoices/meta", methods=["GET"])
def get_ap_invoice_meta():
    return get_column_name(models.ap_invoices)


@account_purchasable_api.route("/expense/attachments/data", methods=["GET", "POST"])
def get_ap_expense_attachments_data():
    model = models.ap_expense_attachments
    start = request.form.get("start", type=int)
    length = request.form.get("length", type=int)
    draw = request.form.get("draw", type=int)
    return get_table_data(model, start, length, draw)


@account_purchasable_api.route("/expense/attachments/meta", methods=["GET"])
def get_ap_expense_attachments_meta():
    return get_column_name(models.ap_expense_attachments)


@account_purchasable_api.route("/expense/headers/data", methods=["GET", "POST"])
def get_ap_expense_headers_data():
    model = models.ap_expense_headers
    start = request.form.get("start", type=int)
    length = request.form.get("length", type=int)
    draw = request.form.get("draw", type=int)
    return get_table_data(model, start, length, draw)


@account_purchasable_api.route("/expense/headers/meta", methods=["GET"])
def get_ap_expense_headers_meta():
    return get_column_name(models.ap_expense_headers)


@account_purchasable_api.route("/expense/lines/data", methods=["GET", "POST"])
def get_ap_expense_lines_data():
    model = models.ap_expense_lines
    start = request.form.get("start", type=int)
    length = request.form.get("length", type=int)
    draw = request.form.get("draw", type=int)
    return get_table_data(model, start, length, draw)


@account_purchasable_api.route("/expense/lines/meta", methods=["GET"])
def get_ap_expense_lines_meta():
    return get_column_name(models.ap_expense_lines)
