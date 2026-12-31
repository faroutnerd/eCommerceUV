import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.environ["DATABASE_URL"]

USER_SERVICE_URL = os.getenv("USER_SERVICE_URL", "http://localhost:5001")