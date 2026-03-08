from __future__ import annotations

import hashlib
import hmac
import json
import time
from uuid import uuid4


def timestamp_ms() -> str:
    return str(int(time.time() * 1000))


def build_parameter_string(method: str, params: dict | None = None, json_body: dict | None = None) -> str:
    method = method.upper()
    params = {k: v for k, v in (params or {}).items() if v is not None}
    if method in {"GET", "DELETE"}:
        return "&".join(f"{k}={params[k]}" for k in sorted(params))
    if method == "POST":
        return json.dumps(json_body or {}, separators=(",", ":"), ensure_ascii=False)
    return ""


def sign(access_key: str, secret: str, ts: str, parameter_string: str) -> str:
    payload = f"{access_key}{ts}{parameter_string}".encode()
    return hmac.new(secret.encode(), payload, hashlib.sha256).hexdigest()


def external_oid(prefix: str = "mexc-bot") -> str:
    return f"{prefix}-{uuid4().hex[:20]}"
