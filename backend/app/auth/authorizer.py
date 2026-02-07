from functools import wraps
from flask_jwt_extended import get_jwt
from app.exceptions import UnauthorizedException


def require_scope(required_scope: str):
    """
    Ensures the access token contains the required OAuth2 scope.
    """

    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            claims = get_jwt()

            # Azure puts delegated scopes in `scp`
            token_scopes = claims.get("scp", "")
            token_scopes = token_scopes.split()

            if required_scope not in token_scopes:
                raise UnauthorizedException(
                    f"Required scope '{required_scope}' not found in token"
                )

            return fn(*args, **kwargs)

        return wrapper

    return decorator