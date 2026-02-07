from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required
from app.auth.authorizer import require_scope
from app.services.watchlist_service import WatchlistService
from app.utils.auth import get_current_user

watchlist_bp = Blueprint(
    "watchlist",
    __name__,
    url_prefix="/watchlist"
)


@watchlist_bp.route("/", methods=["GET"])
@jwt_required()
@require_scope("User.Login")
def get_watchlist():
    """
    Get authenticated user's watchlist with live prices.
    """
    user = get_current_user()

    watchlist = WatchlistService.get_watchlist(user)
    return jsonify(watchlist), 200


@watchlist_bp.route("/<int:crypto_id>", methods=["POST"])
@jwt_required()
@require_scope("User.Login")
def add_to_watchlist(crypto_id: int):
    """
    Add a cryptocurrency to the user's watchlist.
    """
    user = get_current_user()

    WatchlistService.add_crypto(user, crypto_id)
    return jsonify({"message": "Added to watchlist"}), 201


@watchlist_bp.route("/<int:crypto_id>", methods=["DELETE"])
@jwt_required()
@require_scope("User.Login")
def remove_from_watchlist(crypto_id: int):
    """
    Remove a cryptocurrency from the user's watchlist.
    """
    user = get_current_user()

    WatchlistService.remove_crypto(user, crypto_id)
    return jsonify({"message": "Removed from watchlist"}), 200