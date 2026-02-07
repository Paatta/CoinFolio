from flask import jsonify
from app.exceptions import AppException


def register_error_handlers(app):

    @app.errorhandler(AppException)
    def handle_app_exception(error):
        return jsonify(error.to_dict()), error.status_code

    @app.errorhandler(404)
    def handle_404(_):
        return jsonify({"error": "Resource not found"}), 404

    @app.errorhandler(500)
    def handle_500(_):
        return jsonify({"error": "Internal server error"}), 500