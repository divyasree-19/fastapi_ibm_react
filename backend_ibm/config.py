from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from tortoise.contrib.fastapi import register_tortoise

# ============================================================
# JWT Configuration
# ============================================================

# To generate a new SECRET_KEY:
# >>> python
# >>> import os
# >>> print(os.urandom(24).hex())
SECRET_KEY = "1e9296dfa1e716527a2e9c2d56b571fa397c035ef29bcad1"
ALGORITHM = "HS256"


# ============================================================
# Database Initialization
# ============================================================

def init_db(app: FastAPI):
    """
    Register Tortoise ORM with FastAPI.
    """
    register_tortoise(
        app,
        db_url="sqlite://db.sqlite3",
        modules={"models": ["models"]},
        generate_schemas=True,
        add_exception_handlers=True,
    )


# ============================================================
# Aerich Configuration (for migrations)
# ============================================================

TORTOISE_ORM = {
    "connections": {"default": "sqlite://db.sqlite3"},
    "apps": {
        "models": {
            "models": ["models", "aerich.models"],
            "default_connection": "default",
        },
    },
}


# ============================================================
# App Factory
# ============================================================

def create_app() -> FastAPI:
    app = FastAPI(title="IBM Classic API Connector")

    # ✅ Enable CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[
            "http://127.0.0.1:5173",
            "http://localhost:5173",
        ],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Initialize DB
    init_db(app)

    return app
