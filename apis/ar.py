from flask import Blueprint, request
from utils import get_table_data, get_column_name
import models

account_receivable_api = Blueprint(
    "account_receivable", __name__, template_folder="templates",url_prefix = "/ar"
)


@account_receivable_api.route(
    "/invoice/register/data", methods=["GET", "POST"]
)
def get_ar_invoice_register_data():
    model = models.ar_invoice_register
    start = request.form.get("start", type=int)
    length = request.form.get("length", type=int)
    draw = request.form.get("draw", type=int)
    return get_table_data(model, start, length, draw)


@account_receivable_api.route(
    "/invoice/register/meta", methods=["GET"]
)
def get_ar_expense_lines_meta():
    return get_column_name(models.ar_invoice_register)


@account_receivable_api.route(
    "/invoice/attachments/data", methods=["GET", "POST"]
)
def get_ar_invoice_attachments_data():
    model = models.ar_invoice_attachments
    start = request.form.get("start", type=int)
    length = request.form.get("length", type=int)
    draw = request.form.get("draw", type=int)
    return get_table_data(model, start, length, draw)


@account_receivable_api.route(
    "/invoice/attachments/meta", methods=["GET"]
)
def get_ar_invoice_attachments_meta():
    return get_column_name(models.ar_invoice_attachments)


@account_receivable_api.route(
    "/receipt/register/data", methods=["GET", "POST"]
)
def get_ar_receipt_register_data():
    model = models.ar_receipt_register
    start = request.form.get("start", type=int)
    length = request.form.get("length", type=int)
    draw = request.form.get("draw", type=int)
    return get_table_data(model, start, length, draw)


@account_receivable_api.route(
    "/receipt/register/meta", methods=["GET"]
)
def get_ar_receipt_register_meta():
    return get_column_name(models.ar_receipt_register)


@account_receivable_api.route(
    "/receipt/attachments/data", methods=["GET", "POST"]
)
def get_ar_receipt_attachments_data():
    model = models.ar_receipt_attachments
    start = request.form.get("start", type=int)
    length = request.form.get("length", type=int)
    draw = request.form.get("draw", type=int)
    return get_table_data(model, start, length, draw)


@account_receivable_api.route(
    "/receipt/attachments/meta", methods=["GET"]
)
def get_ar_receipt_attachments_meta():
    return get_column_name(models.ar_receipt_attachments)
