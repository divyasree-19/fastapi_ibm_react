from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from models import User
from utils.jwt_handler import create_token
import SoftLayer

router = APIRouter()

class AuthRequest(BaseModel):
    username: str
    api_key: str

@router.post("/auth")
async def authenticate_user(data: AuthRequest):
    client = SoftLayer.Client(username=data.username, api_key=data.api_key)
    try:
        client['Account'].getObject()
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid IBM credentials")

    token = create_token(data.username)
    user, created = await User.get_or_create(username=data.username, defaults={"api_key": data.api_key, "token": token})
    if not created:
        user.api_key = data.api_key
        user.token = token
        await user.save()

    return {"message": "Authenticated", "token": token}
