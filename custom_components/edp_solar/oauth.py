"""OAuth helpers for EDP Solar's Hosted UI."""

from __future__ import annotations

import base64
from dataclasses import dataclass
import hashlib
import json
import secrets
from urllib.parse import parse_qs, urlencode, urlparse

import requests

from .const import CLIENT_ID, CLIENT_SECRET


HOSTED_UI = "https://prd-accountlinking.auth.eu-west-1.amazoncognito.com"
REDIRECT_URI = "edpc://solar"


class OAuthError(Exception):
    """The Hosted UI callback could not be exchanged safely."""


@dataclass(frozen=True)
class OAuthResult:
    """Long-lived data required by the integration."""

    refresh_token: str
    cognito_username: str


def _base64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


def build_authorization_url(state: str | None = None, verifier: str | None = None):
    """Build a PKCE authorization URL and return its ephemeral state."""
    state = state or _base64url(secrets.token_bytes(24))
    verifier = verifier or _base64url(secrets.token_bytes(48))
    challenge = _base64url(hashlib.sha256(verifier.encode()).digest())
    query = urlencode(
        {
            "response_type": "code",
            "client_id": CLIENT_ID,
            "redirect_uri": REDIRECT_URI,
            "scope": "openid profile email",
            "state": state,
            "code_challenge": challenge,
            "code_challenge_method": "S256",
        }
    )
    return state, verifier, f"{HOSTED_UI}/oauth2/authorize?{query}"


def _username_from_id_token(id_token: str) -> str:
    """Read the Cognito subject from the signed token without logging it."""
    try:
        payload = id_token.split(".")[1]
        payload += "=" * (-len(payload) % 4)
        claims = json.loads(base64.urlsafe_b64decode(payload))
        return claims["cognito:username"]
    except (IndexError, KeyError, ValueError, UnicodeDecodeError) as err:
        raise OAuthError("The token has no Cognito username") from err


def exchange_callback(callback_url: str, expected_state: str, verifier: str) -> OAuthResult:
    """Validate the app callback and exchange its one-time code."""
    parsed = urlparse(callback_url.strip())
    if parsed.scheme != "edpc" or parsed.netloc != "solar":
        raise OAuthError("Unexpected callback")
    query = parse_qs(parsed.query)
    if query.get("state", [None])[0] != expected_state:
        raise OAuthError("Unexpected OAuth state")
    code = query.get("code", [None])[0]
    if not code:
        raise OAuthError("No authorization code")

    try:
        response = requests.post(
            f"{HOSTED_UI}/oauth2/token",
            data={
                "grant_type": "authorization_code",
                "client_id": CLIENT_ID,
                "code": code,
                "redirect_uri": REDIRECT_URI,
                "code_verifier": verifier,
            },
            auth=(CLIENT_ID, CLIENT_SECRET),
            timeout=20,
        )
        response.raise_for_status()
        tokens = response.json()
        refresh_token = tokens["refresh_token"]
        username = _username_from_id_token(tokens["id_token"])
    except (KeyError, ValueError, requests.RequestException) as err:
        raise OAuthError("Token exchange failed") from err

    return OAuthResult(refresh_token=refresh_token, cognito_username=username)
