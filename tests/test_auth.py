"""Tests for the authentication module."""
import pytest
from app.auth import hash_password, verify_password

def test_password_hashing():
    password = "SecureP@ss123"
    hashed = hash_password(password)
    assert "$" in hashed
    assert verify_password(password, hashed)

def test_wrong_password():
    hashed = hash_password("correct_password")
    assert not verify_password("wrong_password", hashed)

def test_hash_uniqueness():
    h1 = hash_password("same_password")
    h2 = hash_password("same_password")
    assert h1 != h2  # Different salts
