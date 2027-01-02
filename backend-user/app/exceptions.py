from ecommerce_common.exceptions import AppError

class EmailAlreadyExistsError(AppError):
    status_code = 409
    message = "Email already registered"

class UserNotFoundError(AppError):
    status_code = 404
    message = "User not found"