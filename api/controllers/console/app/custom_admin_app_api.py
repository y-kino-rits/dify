from flask import request
from flask_login import current_user
from flask_restx import Resource, Namespace
from controllers.console import api
from extensions.ext_database import db
from services.app_service import AppService
from models import Account
import uuid

ADMIN_KEY = "YOUR_SECRET_ADMIN_KEY"

def _require_token():
    """Simple Authorization header check."""
    auth_header = request.headers.get("Authorization")
    if not auth_header or not auth_header.startswith("Bearer "):
        return None

    token = auth_header.replace("Bearer ", "").strip()
    return token == ADMIN_KEY


class AdminCreateAppApi(Resource):
    def post(self):
        """Create app without CSRF / login"""

        return {
            "result": "ok"
        }, 200

        # TODO:API KEY 認証
        # if not _require_token():
        #     return {"error": "Unauthorized"}, 401

        # args = request.json or {}
        # name = args.get("name")
        # mode = args.get("mode", "workflow")

        # if not name or not mode:
        #     return {"error": "name & mode are required"}, 400

        # tenant_id = current_user.current_tenant_id
        # account   = current_user

        # app_service = AppService()
        # app = app_service.create_app(tenant_id, args, account)

        # return {
        #     "id": str(app.id),
        #     "name": app.name,
        #     "mode": app.mode,
        # }, 201

