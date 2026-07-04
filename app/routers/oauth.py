from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from datetime import timedelta, datetime
import urllib.request
import urllib.parse
import json

from app.database import get_db
from app.models import User, OAuthProvider
from app.auth import create_access_token, create_refresh_token, ACCESS_TOKEN_EXPIRE_MINUTES, REFRESH_TOKEN_EXPIRE_DAYS
from app.schemas import Token

router = APIRouter(
    prefix="/auth",
    tags=["OAuth"]
)

import os

# Configuration placeholders
GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID", "")
GOOGLE_CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET", "")

FRONTEND_URL = "http://localhost:5173"

@router.get("/oauth/{provider}")
def oauth_login(provider: str):
    if provider == "google":
        auth_url = (
            f"https://accounts.google.com/o/oauth2/v2/auth?"
            f"response_type=code&client_id={GOOGLE_CLIENT_ID}&"
            f"redirect_uri={FRONTEND_URL}/auth/callback/google&"
            f"scope=openid%20email%20profile&access_type=offline"
        )
        return {"url": auth_url}
    
    raise HTTPException(status_code=400, detail="Unsupported provider")

def get_google_user(code: str):
    data = urllib.parse.urlencode({
        "client_id": GOOGLE_CLIENT_ID,
        "client_secret": GOOGLE_CLIENT_SECRET,
        "code": code,
        "grant_type": "authorization_code",
        "redirect_uri": f"{FRONTEND_URL}/auth/callback/google"
    }).encode("utf-8")
    
    try:
        req = urllib.request.Request("https://oauth2.googleapis.com/token", data=data)
        with urllib.request.urlopen(req) as res:
            token_data = json.loads(res.read().decode())
            
        if "access_token" not in token_data:
            return None
            
        req2 = urllib.request.Request("https://www.googleapis.com/oauth2/v2/userinfo")
        req2.add_header("Authorization", f"Bearer {token_data['access_token']}")
        with urllib.request.urlopen(req2) as res2:
            return json.loads(res2.read().decode())
    except Exception as e:
        print("Google OAuth error:", e)
        return None

def authenticate_oauth_user(db: Session, email: str, provider: str, provider_id: str, name: str, avatar: str = None):
    user = db.query(User).filter(User.email == email).first()
    
    if not user:
        user = User(
            email=email,
            full_name=name,
            provider=provider,
            is_verified=1,
            avatar_url=avatar
        )
        if provider == "google":
            user.google_id = provider_id
        db.add(user)
        db.commit()
        db.refresh(user)
    else:
        # Update existing user
        if provider == "google" and not user.google_id:
            user.google_id = provider_id
            
        if not user.avatar_url and avatar:
            user.avatar_url = avatar
            
        db.commit()
        
    access_token = create_access_token({"sub": str(user.id)}, timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    refresh_token = create_refresh_token({"sub": str(user.id)})
    
    return {"access_token": access_token, "refresh_token": refresh_token, "token_type": "bearer"}

@router.post("/oauth/{provider}/callback")
async def oauth_callback(provider: str, req: Request, db: Session = Depends(get_db)):
    body = await req.json()
    code = body.get("code")
    if not code:
        raise HTTPException(status_code=400, detail="Code is missing")
        
    user_info = None
    
    if provider == "google":
        user_info = get_google_user(code)
        if not user_info:
            raise HTTPException(status_code=400, detail="Invalid Google OAuth code")
        return authenticate_oauth_user(db, user_info.get("email"), "google", str(user_info.get("id")), user_info.get("name"), user_info.get("picture"))
        
    raise HTTPException(status_code=400, detail="Unsupported provider")
