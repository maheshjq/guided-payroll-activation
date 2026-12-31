"""Password hashing and token digests."""

from onboardx.infra.security import hash_password, new_token, token_digest, verify_password


def test_password_round_trip_and_salt():
    stored = hash_password("analyst123")
    assert stored.startswith("pbkdf2_sha256$")
    assert verify_password("analyst123", stored)
    assert not verify_password("wrong", stored)
    assert hash_password("analyst123") != stored  # fresh salt each time


def test_verify_rejects_malformed_hashes():
    assert not verify_password("x", "plain-text")
    assert not verify_password("x", "md5$1$aa$bb")


def test_tokens_are_random_and_digest_is_stable():
    a, b = new_token(), new_token()
    assert a != b and len(a) >= 32
    assert token_digest(a) == token_digest(a)
    assert len(token_digest(a)) == 64
