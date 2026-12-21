"""Password hashing (Argon2id/bcrypt), SHA-256 token hashing, and JWT utilities.

Spec (Page 4):
- One-way password hashing (Argon2id preferred; bcrypt fallback).
- Short-lived signed JWT access tokens (15m, iss='lcdrm-api', aud='lcdrm-web', sub, role, exp, jti).
- 64-byte random refresh tokens stored as SHA-256 hashes in PostgreSQL (refresh_sessions).
"""
