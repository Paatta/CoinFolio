from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required
from app.auth.authorizer import require_scope

from app.services.portfolio_service import PortfolioService
from app.utils.auth import get_current_user

portfolio_bp = Blueprint(
    "portfolio",
    __name__,
    url_prefix="/portfolios"
)


@portfolio_bp.route("/", methods=["GET"])
@jwt_required()
@require_scope("User.Login")
def get_portfolios():
    """
    Get all portfolios for the authenticated user.
    """
    user = get_current_user()

    portfolios = PortfolioService.get_all_portfolios(user)

    return jsonify([
        {
            "id": p.id,
            "name": p.name
        }
        for p in portfolios
    ]), 200


@portfolio_bp.route("/", methods=["POST"])
@jwt_required()
@require_scope("User.Login")
def create_portfolio():
    """
    Create a new portfolio for the authenticated user.
    """
    user = get_current_user()
    data = request.get_json()

    portfolio = PortfolioService.create_portfolio(
        user=user,
        name=data.get("name")
    )

    return jsonify({
        "id": portfolio.id,
        "name": portfolio.name
    }), 201


@portfolio_bp.route("/<int:portfolio_id>", methods=["GET"])
@jwt_required()
@require_scope("User.Login")
def get_portfolio(portfolio_id: int):
    """
    Get a portfolio with holdings and valuation.
    """
    user = get_current_user()

    portfolio_data = PortfolioService.get_portfolio(
        user=user,
        portfolio_id=portfolio_id
    )

    return jsonify(portfolio_data), 200


@portfolio_bp.route("/<int:portfolio_id>", methods=["DELETE"])
@jwt_required()
@require_scope("User.Login")
def delete_portfolio(portfolio_id: int):
    """
    Delete a portfolio owned by the authenticated user.
    """
    user = get_current_user()

    PortfolioService.delete_portfolio(
        user=user,
        portfolio_id=portfolio_id
    )

    return jsonify({"message": "Portfolio deleted"}), 200


@portfolio_bp.route("/<int:portfolio_id>/holdings", methods=["POST"])
@jwt_required()
@require_scope("User.Login")
def add_holding(portfolio_id: int):
    """
    Add or increase a holding in a portfolio.
    """
    user = get_current_user()
    data = request.get_json()

    PortfolioService.add_holding(
        user=user,
        portfolio_id=portfolio_id,
        crypto_id=data.get("crypto_id"),
        amount=float(data.get("amount"))
    )

    return jsonify({"message": "Holding added"}), 201