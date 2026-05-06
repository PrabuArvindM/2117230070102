import requests
import os

from dotenv import load_dotenv
from app.config.auth import HEADERS

load_dotenv()

LOG_API = os.getenv("LOG_API")

def Log(stack, level, package, message):

    payload = {
        "stack": stack,
        "level": level,
        "package": package,
        "message": message
    }

    try:

        response = requests.post(
            LOG_API,
            headers=HEADERS,
            json=payload
        )

        print("LOG CREATED:", response.json())

    except Exception as error:

        print("LOG ERROR:", str(error))