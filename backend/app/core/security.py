"""Hachage des mots de passe et jetons JWT (KIN-010)."""

from datetime import UTC, datetime, timedelta

import jwt
from passlib.context import CryptContext

from app.core.config import settings

_pwd = CryptContext(schemes=["bcrypt"], deprecated="auto")
ALGORITHM = "HS256"


def hash_password(password: str) -> str:
    return _pwd.hash(password)


def verify_password(password: str, password_hash: str) -> bool:
    return _pwd.verify(password, password_hash)


def create_access_token(user_id: int) -> str:
    expires = datetime.now(UTC) + timedelta(hours=settings.jwt_expires_hours)
    return jwt.encode({"sub": str(user_id), "exp": expires}, settings.jwt_secret, algorithm=ALGORITHM)


def decode_access_token(token: str) -> int:
    """Renvoie l'id utilisateur. Lève jwt.InvalidTokenError si le jeton est invalide ou expiré."""
    payload = jwt.decode(token, settings.jwt_secret, algorithms=[ALGORITHM])
    return int(payload["sub"])


# WIP (KIN-010) — reste à faire :
#   - routes register / login / me dans routers/auth.py
#   - brancher decode_access_token dans core/auth.py (get_current_user)
#   - vrai hash dans le seed
#   - tests
