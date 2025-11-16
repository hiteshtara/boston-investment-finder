from fastapi import APIRouter
import os

router = APIRouter()

CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID", "placeholder")
REDIRECT_URI = os.getenv("GOOGLE_REDIRECT_URI", "http://localhost:8000/auth/google/callback")

@router.get("/google/login")
def google_login():
    url = (
        "https://accounts.google.com/o/oauth2/v2/auth?"
        f"client_id={CLIENT_ID}&"
        f"redirect_uri={REDIRECT_URI}&"
        "response_type=code&"
        "scope=openid email profile"
    )
    return {"auth_url": url}
