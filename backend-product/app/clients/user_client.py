import requests
from app.config import USER_SERVICE_URL
from app.exceptions import SellerNotFoundError, UserServiceUnavailableError

def ensure_user_exists(user_id):
    try:
        response = requests.get(f"{USER_SERVICE_URL}/users/{user_id}", timeout=3)
        if response.status_code == 404:
            raise SellerNotFoundError()
        response.raise_for_status()
    except requests.RequestException as error:
        raise UserServiceUnavailableError() from error