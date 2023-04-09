import logging
from logging.handlers import RotatingFileHandler
from flask import Flask, redirect, render_template, request, session, url_for
from functools import wraps
# from flask_session import Session
# from flask_sqlalchemy import SQLAlchemy
import uuid
import msal
import requests
# import app_config


app = Flask(__name__)
# app.config.from_object(app_config)

# Set up logging
handler = RotatingFileHandler("app.log", maxBytes=10000, backupCount=1)
handler.setLevel(logging.INFO)
formatter = logging.Formatter(
    "%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]"
)
handler.setFormatter(formatter)
app.logger.addHandler(handler)

# initialise flask alchemy
# db = SQLAlchemy(app)
#
# # initialise session
# app.config["SESSION_SQLALCHEMY"] = db
# Session(app)

# This section is needed for url_for("foo", _external=True) to automatically
# generate http scheme when this sample is running on localhost,
# and to generate https scheme when it is deployed behind reversed proxy.
# See also https://flask.palletsprojects.com/en/1.0.x/deploying/wsgi-standalone/#proxy-setups
from werkzeug.middleware.proxy_fix import ProxyFix

app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1)

#
# def login_required(f):
#     @wraps(f)
#     def decorated_function(*args, **kwargs):
#         if not session.get("user"):
#             return redirect(url_for("login"))
#         return f(*args, **kwargs)
#
#     return decorated_function
#
#
# @app.route("/login")
# def login():
#     # Technically we could use empty list [] as scopes to do just sign in,
#     # here we choose to also collect end user consent upfront
#     session["flow"] = _build_auth_code_flow(scopes=app_config.SCOPE)
#     session["state"] = str(uuid.uuid4())
#     return redirect(session["flow"]["auth_uri"])
#
#
# @app.route(
#     app_config.REDIRECT_PATH
# )  # Its absolute URL must match your app's redirect_uri set in AAD
# def authorized():
#     try:
#         cache = _load_cache()
#         result = _build_msal_app(cache=cache).acquire_token_by_auth_code_flow(
#             session["flow"], request.args
#         )
#         if "error" in result:
#             app.logger.info("error login")
#             return render_template("auth_error.html", result=result)
#         session["user"] = result.get("id_token_claims")
#         _save_cache(cache)
#     except ValueError:  # Usually caused by CSRF
#         pass  # Simply ignore them
#     return redirect(url_for("index.index"))
#
#
# @app.route("/logout")
# def logout():
#     session.clear()  # Wipe out user and its token cache from session
#     return redirect(  # Also logout from your tenant's web session
#         app_config.AUTHORITY
#         + "/oauth2/v2.0/logout"
#         + "?post_logout_redirect_uri="
#         + url_for("index.index", _external=True)
#     )
#
#
# @app.route("/graphcall")
# def graphcall():
#     token = _get_token_from_cache(app_config.SCOPE)
#     if not token:
#         return redirect(url_for("login"))
#     graph_data = requests.get(  # Use token to call downstream service
#         app_config.ENDPOINT,
#         headers={"Authorization": "Bearer " + token["access_token"]},
#     ).json()
#     return render_template("display.html", result=graph_data)
#
#
# def _load_cache():
#     cache = msal.SerializableTokenCache()
#     if session.get("token_cache"):
#         cache.deserialize(session["token_cache"])
#     return cache
#
#
# def _save_cache(cache):
#     if cache.has_state_changed:
#         session["token_cache"] = cache.serialize()
#
#
# def _build_msal_app(cache=None, authority=None):
#     app.logger.info("build msal")
#     return msal.ConfidentialClientApplication(
#         app_config.CLIENT_ID,
#         authority=authority or app_config.AUTHORITY,
#         client_credential=app_config.CLIENT_SECRET,
#         token_cache=cache,
#     )

#
# def _build_auth_code_flow(authority=None, scopes=None):
#     app.logger.info("building auth code flow...")
#     return _build_msal_app(authority=authority).initiate_auth_code_flow(
#         scopes or [], redirect_uri=url_for("authorized", _external=True)
#     )
#
#
# def _get_token_from_cache(scope=None):
#     cache = _load_cache()  # This web app maintains one cache per session
#     cca = _build_msal_app(cache=cache)
#     accounts = cca.get_accounts()
#     if accounts:  # So all account(s) belong to the current signed-in user
#         result = cca.acquire_token_silent(scope, account=accounts[0])
#         _save_cache(cache)
#         return result


from apis.root import root
from apis.gl import general_ledger_api
from apis.po import purchase_order_api
from apis.ap import account_purchasable_api
from apis.ar import account_receivable_api

app.register_blueprint(root)
app.register_blueprint(general_ledger_api)
app.register_blueprint(purchase_order_api)
app.register_blueprint(account_purchasable_api)
app.register_blueprint(account_receivable_api)


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0")
