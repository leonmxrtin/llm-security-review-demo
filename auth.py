"""Access control for the admin endpoints."""

import hmac
import os

PROTECTED = {"/admin/stats"}


def is_allowed(path, headers):
    """Allow public paths, and protected ones with the right bearer token."""
    if path not in PROTECTED:
        return True
    token = os.environ.get("ADMIN_TOKEN", "")
    return hmac.compare_digest(headers.get("Authorization", ""), f"Bearer {token}".strip())
