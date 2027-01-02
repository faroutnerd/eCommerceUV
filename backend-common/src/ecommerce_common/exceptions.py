class AppError(Exception):
    status_code = 500
    message = "Something went wrong"