"""Sign in with Google, using Google's standard way for websites with a server
(OpenID Connect, the "authorization code" flow).

How it works, step by step:
1. Continue with Google sends you to Google's page with our app's id, a random "state"
   and a random "nonce". Both are also kept in your session cookie.
2. You choose your Google account. Google sends you back to /auth/google/callback with
   the same state and a one-time code.
3. We check the state matches (so nobody else can start a sign-in for you), then our
   server swaps the code for an "ID token", talking straight to Google over HTTPS with
   our secret key.
4. We read the ID token and check it is from Google (iss), meant for us (aud), not out
   of date (exp) and carries our nonce. Then we use only its "sub": Google's ID number
   for your account, which never changes and is never given to anyone else.

Google says a token that arrives this way, straight from Google over HTTPS with our
secret, can be trusted without checking its signature. We never take an ID token from
the browser, where it could be faked.

We ask for "openid email" because Google needs openid plus email or profile. We don't
keep the email, the name or the photo: only the sub.
"""
import base64
import json
import os
import secrets
import time
from urllib.parse import urlencode

import requests

AUTH_URL = "https://accounts.google.com/o/oauth2/v2/auth"
TOKEN_URL = "https://oauth2.googleapis.com/token"
ISSUERS = ("https://accounts.google.com", "accounts.google.com")
SCOPE = "openid email"
CLOCK_LEEWAY = 60          # seconds: computers' clocks can be a little apart

CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID", "").strip()
CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET", "").strip()


class GoogleError(Exception):
    """Something about the Google sign-in wasn't right. The message is for the logs, not the page."""


def enabled():
    """The Google button only shows when both keys are set (.env on the laptop, Environment on Render)."""
    return bool(CLIENT_ID and CLIENT_SECRET)


def new_secret():
    return secrets.token_urlsafe(24)


def same(given, expected):
    """Compare in a way that takes the same time whatever the answer (so it can't be guessed bit by bit).
    Works on bytes, because the plain-text version crashes on letters like é."""
    if not isinstance(given, str) or not isinstance(expected, str) or not expected:
        return False
    return secrets.compare_digest(given.encode("utf-8"), expected.encode("utf-8"))


def sign_in_url(redirect_uri, state, nonce):
    return AUTH_URL + "?" + urlencode({
        "client_id": CLIENT_ID,
        "redirect_uri": redirect_uri,
        "response_type": "code",
        "scope": SCOPE,
        "state": state,
        "nonce": nonce,
        "prompt": "select_account",    # always let people pick which Google account
    })


def exchange(code, redirect_uri):
    """Swap the one-time code for Google's ID token, server to server."""
    if not code:
        raise GoogleError("no code")
    try:
        answer = requests.post(TOKEN_URL, timeout=10, data={
            "code": code,
            "client_id": CLIENT_ID,
            "client_secret": CLIENT_SECRET,
            "redirect_uri": redirect_uri,
            "grant_type": "authorization_code",
        })
    except requests.RequestException as err:
        raise GoogleError(f"couldn't reach Google: {type(err).__name__}")
    if answer.status_code != 200:
        raise GoogleError(f"Google said {answer.status_code}")
    try:
        token = answer.json().get("id_token")
    except ValueError:
        raise GoogleError("Google's answer wasn't JSON")
    if not isinstance(token, str) or not token:
        raise GoogleError("no ID token")
    return token


def read_claims(id_token):
    """An ID token is three parts joined by dots. The middle part holds the facts (claims)."""
    parts = id_token.split(".")
    if len(parts) != 3:
        raise GoogleError("not an ID token")
    middle = parts[1] + "=" * (-len(parts[1]) % 4)
    try:
        claims = json.loads(base64.urlsafe_b64decode(middle))
    except ValueError:
        raise GoogleError("couldn't read the ID token")
    if not isinstance(claims, dict):
        raise GoogleError("couldn't read the ID token")
    return claims


def check_claims(claims, nonce, now=None):
    """Return Google's ID number (sub) for the account, if every check passes."""
    now = time.time() if now is None else now
    if claims.get("iss") not in ISSUERS:
        raise GoogleError("not from Google")
    audience = claims.get("aud")
    if not (audience == CLIENT_ID or (isinstance(audience, list) and CLIENT_ID in audience)):
        raise GoogleError("meant for another app")
    expires = claims.get("exp")
    if not isinstance(expires, (int, float)) or isinstance(expires, bool) or expires + CLOCK_LEEWAY < now:
        raise GoogleError("out of date")
    if not same(claims.get("nonce"), nonce):
        raise GoogleError("nonce doesn't match")
    sub = claims.get("sub")
    if not isinstance(sub, str) or not sub or len(sub) > 255:
        raise GoogleError("no account id")
    return sub
