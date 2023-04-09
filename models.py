# from app import app, db
#
# with app.app_context():
#     app_metadata = db.Table(
#         "app_metadata", db.metadata, autoload_with=db.engine, schema="public"
#     )
#     fnd_lob = db.Table(
#         "fnd_lobs", db.metadata, autoload_with=db.engine, schema="applsys"
#     )
#     general_ledger = db.Table(
#         "gl_journal_mv", db.metadata, autoload_with=db.engine, schema="public"
#     )
#     po_requisition_headers = db.Table(
#         "po_requisition_headers_mv",
#         db.metadata,
#         autoload_with=db.engine,
#         schema="public",
#     )
#     po_requisition_lines = db.Table(
#         "po_requisition_lines_mv", db.metadata, autoload_with=db.engine, schema="public"
#     )
#     po_requisition_action_history = db.Table(
#         "po_requisition_action_history_mv",
#         db.metadata,
#         autoload_with=db.engine,
#         schema="public",
#     )
#     po_requisition_attachments = db.Table(
#         "po_requisition_attachments_mv",
#         db.metadata,
#         autoload_with=db.engine,
#         schema="public",
#     )
#     po_headers = db.Table(
#         "po_headers_mv", db.metadata, autoload_with=db.engine, schema="public"
#     )
#     po_lines = db.Table(
#         "po_lines_mv", db.metadata, autoload_with=db.engine, schema="public"
#     )
#     po_action_history = db.Table(
#         "po_action_history_mv", db.metadata, autoload_with=db.engine, schema="public"
#     )
#     po_attachments = db.Table(
#         "po_attachments_mv", db.metadata, autoload_with=db.engine, schema="public"
#     )
#
#     ap_invoice_attachments = db.Table(
#         "ap_invoice_attachments_mv",
#         db.metadata,
#         autoload_with=db.engine,
#         schema="public",
#     )
#     ap_invoices = db.Table(
#         "ap_invoices_mv", db.metadata, autoload_with=db.engine, schema="public"
#     )
#     ap_expense_attachments = db.Table(
#         "ap_expense_attachments_mv",
#         db.metadata,
#         autoload_with=db.engine,
#         schema="public",
#     )
#     ap_expense_headers = db.Table(
#         "ap_expense_headers_mv", db.metadata, autoload_with=db.engine, schema="public"
#     )
#     ap_expense_lines = db.Table(
#         "ap_expense_lines_mv", db.metadata, autoload_with=db.engine, schema="public"
#     )
#
#     ar_invoice_register = db.Table(
#         "ar_invoice_register_mv", db.metadata, autoload_with=db.engine, schema="public"
#     )
#     ar_invoice_attachments = db.Table(
#         "ar_invoice_attachments_mv",
#         db.metadata,
#         autoload_with=db.engine,
#         schema="public",
#     )
#     ar_receipt_register = db.Table(
#         "ar_receipt_register_mv", db.metadata, autoload_with=db.engine, schema="public"
#     )
#     ar_receipt_attachments = db.Table(
#         "ar_receipt_attachments_mv",
#         db.metadata,
#         autoload_with=db.engine,
#         schema="public",
#     )
