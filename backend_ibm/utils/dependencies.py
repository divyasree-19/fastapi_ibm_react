from fastapi import HTTPException, Security
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from models import User
from utils.jwt_handler import verify_token

security = HTTPBearer()

async def get_current_user(credentials: HTTPAuthorizationCredentials = Security(security)):
    token = credentials.credentials
    username = verify_token(token)
    if not username:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

    user = await User.get_or_none(username=username)
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    return user


# Here’s what happens behind the scenes:
# FastAPI reads the Authorization header (because of security = HTTPBearer()).
# It automatically extracts the token (the part after Bearer).
# The token is sent to your verify_token() function in jwt_handler.py.
# That function:
# Checks if the token is valid and not expired.
# If valid → returns the username.
# If invalid/expired → returns None.
# Then get_current_user() uses that username to find the user in your database.
# If found → returns the user object (so the route knows who is making the request).
# If not found → raises 401 Unauthorized.