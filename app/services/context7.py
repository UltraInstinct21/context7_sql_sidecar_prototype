import os, time
import requests
CONTEXT7_BASE = "https://context7.com/api/v2"
# ── Local per-version mock (fallback when API is unreachable) ────
_MOCK = {
    "jsonb" : "PostgreSQL {v}: jsonb_extract_path_text(col, 'key') returns text.",
    "date" : "PostgreSQL {v}: date_trunc('month', ts) truncates to month start.",
    "window": "PostgreSQL {v}: ROW_NUMBER() OVER (PARTITION BY x ORDER BY y).",
    "default": "PostgreSQL {v}: Standard SELECT / JOIN / WHERE / GROUP BY syntax."
}
def _mock(query: str, version: str) -> str:
    for kw, tmpl in _MOCK.items():
        if kw in query.lower():
            return tmpl.format(v=version)
    return _MOCK["default"].format(v=version)
def _headers() -> dict:
    key = os.getenv("CONTEXT7_API_KEY", "")
    return {"Authorization": f"Bearer {key}"} if key else {}
# ── Exponential backoff helper ───────────────────────────────────
def _get(url: str, params: dict, retries: int = 3) -> requests.Response:
    for attempt in range(retries):
        resp = requests.get(url, headers=_headers(), params=params, timeout=10)
        if resp.status_code == 429:
            time.sleep(2 ** attempt) # 1s, 2s, 4s
            continue
        resp.raise_for_status()
        return resp
    raise RuntimeError("Context7 rate limit: max retries exceeded")
# ── Step 1: resolve library ID ───────────────────────────────────
def _resolve_library(version: str, query: str) -> str:
    resp = _get(
        f"{CONTEXT7_BASE}/libs/search",
        {"libraryName": f"postgresql {version}", "query": query}
    )
    libraries = resp.json()
    if not libraries:
        raise ValueError(f"No Context7 library found for PostgreSQL {version}")
    # Pick the highest-trust result
    best = max(libraries, key=lambda l: l.get("trustScore", 0))
    return best["id"]
# ── Step 2: fetch version-scoped docs ────────────────────────────
def _fetch_context(lib_id: str, query: str) -> str:
    resp = _get(
        f"{CONTEXT7_BASE}/context",
        {"libraryId": lib_id, "query": query, "type": "txt"}
    )
    return resp.text
# ── Public API ───────────────────────────────────────────────────
def fetch_docs(query: str, version: str) -> str:
    enabled = os.getenv("CONTEXT7_ENABLED", "true").lower() == "true"
    if not enabled:
        return _mock(query, version)
    try:
        lib_id = _resolve_library(version, query)
        return _fetch_context(lib_id, query)
    except Exception as e:
        print(f"[context7] fallback ({e})")
        return _mock(query, version)