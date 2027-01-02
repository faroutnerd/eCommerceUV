from ecommerce_common.exceptions import AppError

class ProductNotFoundError(AppError):
    status_code = 404
    message = "Product not found"

class SellerNotFoundError(AppError):
    status_code = 400
    message = "Seller does not exist"

class UserServiceUnavailableError(AppError):
    status_code = 503
    message = "User service is unavailable"