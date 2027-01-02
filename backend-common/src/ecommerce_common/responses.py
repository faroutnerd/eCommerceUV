def success(data, status=200):
    return {"success": True, "data": data}, status

def failure(message, status, details=None):
    error = {"message": message}
    if details:
        error["details"] = details
    return {"success": False, "error": error}, status