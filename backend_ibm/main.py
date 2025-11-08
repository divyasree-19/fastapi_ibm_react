from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import SoftLayer
from SoftLayer import SoftLayerAPIError
from config import init_db
from config import create_app
from routes.auth_routes import router as auth_router
from routes.server_routes import router as server_router
app = create_app()


init_db(app)

# Include routers
app.include_router(auth_router)
app.include_router(server_router)






































#
# app = FastAPI()
#
# # ✅ Step 1: Define the structure of the incoming payload
# class AuthRequest(BaseModel):
#     username: str
#     api_key: str
#
# # Allow React frontend to talk to FastAPI backend
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=[
#         "http://127.0.0.1:5173",  # if you're using Vite (React default)
#         "http://localhost:5173",  # for local dev (alternative)
#     ],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )
#
# @app.get("/")
# def home():
#     return {"message": "IBM Classic API connection working!"}
#
# @app.post("/auth")
# def valid_or_not(auth_data: AuthRequest):
#     """
#     API endpoint to verify if provided IBM Classic (SoftLayer) credentials are valid.
#     """
#     try:
#         # ✅ Step 2: Create a SoftLayer client using provided credentials
#         client = SoftLayer.Client(
#             username=auth_data.username,
#             api_key=auth_data.api_key
#         )
#
#         # ✅ Step 3: Try to fetch account info (will fail if credentials are invalid)
#         account_info = client['Account'].getObject()
#
#         # ✅ Step 4: Return success response
#         return {
#             "status": "success",
#             "message": "Valid IBM Classic credentials!",
#             "account_id": account_info.get("id"),
#             "company_name": account_info.get("companyName", "N/A"),
#             "email": account_info.get("email", "N/A")
#         }
#
#     except SoftLayerAPIError as e:
#         # ✅ Step 5: Invalid credentials
#         raise HTTPException(status_code=401, detail=f"Authentication failed: {e.faultString}")
#
#     except Exception as e:
#         # ✅ Step 6: Other unexpected errors
#         raise HTTPException(status_code=500, detail=f"Unexpected error: {str(e)}")
#
#
# @app.post("/servers")
# def list_servers(auth_data: AuthRequest):
#     try:
#         # Create client dynamically
#         client = SoftLayer.Client(
#             username=auth_data.username,
#             api_key=auth_data.api_key
#         )
#
#         # Fetch virtual servers
#         servers = client['Account'].getVirtualGuests()
#
#         return {
#             "status": "success",
#             "total_servers": len(servers),
#             "servers": servers
#         }
#
#     except SoftLayerAPIError as e:
#         raise HTTPException(status_code=401, detail=f"Failed to fetch servers: {e.faultString}")
#
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=f"Unexpected error: {str(e)}")