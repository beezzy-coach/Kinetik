from app.core.security import create_access_token, decode_access_token, hash_password, verify_password


def test_password_roundtrip():
    h = hash_password("motdepasse-solide")
    assert h != "motdepasse-solide"
    assert verify_password("motdepasse-solide", h)
    assert not verify_password("mauvais", h)


def test_token_roundtrip():
    assert decode_access_token(create_access_token(42)) == 42
