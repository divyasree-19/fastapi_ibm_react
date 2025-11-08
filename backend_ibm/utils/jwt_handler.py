import jwt
import datetime #for setting token expiration time.
from config import SECRET_KEY, ALGORITHM

def create_token(username: str):
    payload = {
        "sub": username,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=2)
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    return token


def verify_token(token: str):
    try:
        decoded = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return decoded.get("sub")
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None





# Explanation:
# payload – The data to store inside the token:
# "sub" → subject (the username).
# "exp" → expiration time (2 hours from now).
# jwt.encode(...) – Converts the payload into a signed JWT string.
# The function returns this JWT token — typically used when a user logs in successfully.


# Explanation:
# jwt.decode(...) – Verifies the token using your secret key.
# If valid, returns the username stored in "sub".
# If expired or invalid, returns None.
# ✅ So this function verifies authenticity and extracts username.