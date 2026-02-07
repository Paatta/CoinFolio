class AppException(Exception):
    """Base application exception"""
    status_code = 500
    message = "Internal server error"

    def to_dict(self):
        return {"error": self.message}


class NotFoundException(AppException):
    status_code = 404
    message = "Resource not found"


class BadRequestException(AppException):
    status_code = 400
    message = "Bad request"


class ConflictException(AppException):
    status_code = 409
    message = "Conflict"


class UnauthorizedException(AppException):
    status_code = 401
    message = "Unauthorized"

class ServiceUnavailableException(AppException):
    status_code = 503
    message = "Service unavailable"