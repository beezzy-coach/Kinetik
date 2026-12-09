from fastapi import APIRouter, HTTPException

router = APIRouter()

# TODO: À implémenter par le développeur (KIN-010)
#   POST /api/auth/register  { email, password, first_name }  -> 201 + utilisateur (sans password_hash)
#   POST /api/auth/login     { email, password }              -> { access_token, token_type: "bearer" }
#   GET  /api/auth/me                                        -> utilisateur courant
# Mot de passe haché avec passlib[bcrypt], JWT signé avec settings.jwt_secret (python-jose ou PyJWT).
# Puis remplacer l'utilisateur de démo dans app/core/auth.py par la lecture du jeton.


@router.post("/login", status_code=501)
def login():
    raise HTTPException(status_code=501, detail="Pas encore implémenté (KIN-010)")
