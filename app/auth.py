from functools import wraps
import jwt

from flask import request, jsonify, current_app, g


def token_required(view_function):

    @wraps(view_function)
    def decorated(*args, **kwargs):

        auth_header = request.headers.get("Authorization")

        if not auth_header or not auth_header.startswith("Bearer "):
            return jsonify({"error": "Authorization token is missing"}), 401

        token = auth_header.split(" ", 1)[1].strip()

        if not token:
            return jsonify({"error": "Authorization token is missing"}), 401

        try:
            payload = jwt.decode(
                token,
                current_app.config["SECRET_KEY"],
                algorithms=["HS256"]
            )

            g.user_id = payload["user_id"]

        except (jwt.InvalidTokenError, KeyError):
            return jsonify({"error": "Invalid or expired token"}), 401

        return view_function(*args, **kwargs)

    return decorated