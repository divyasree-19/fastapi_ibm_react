from fastapi import APIRouter, Depends
from models import User
from utils.dependencies import get_current_user
import SoftLayer

router = APIRouter()

@router.get("/servers")
async def list_servers(user: User = Depends(get_current_user)):
    client = SoftLayer.Client(username=user.username, api_key=user.api_key)
    servers = client['Account'].getVirtualGuests()
    return servers
