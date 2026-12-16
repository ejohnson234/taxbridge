"""Wait for cold dev servers, then verify the seeded data and the API proxy."""

import json
import time
from urllib.error import HTTPError
from urllib.request import ProxyHandler, build_opener

opener = build_opener(ProxyHandler({}))
api = "http://127.0.0.1:8000"
web = "http://127.0.0.1:5173"


def read(url):
    deadline = time.monotonic() + 30
    while True:
        try:
            with opener.open(url, timeout=5) as response:
                return response.read()
        except OSError as exc:
            if isinstance(exc, HTTPError) and exc.code not in (502, 503, 504):
                raise
            if time.monotonic() >= deadline:
                raise TimeoutError(f"Server not ready at {url}") from exc
            time.sleep(0.5)


if __name__ == "__main__":
    for origin in (api, web):
        assert json.loads(read(origin + "/api/health")) == {
            "status": "ok",
            "database": "connected",
        }, origin
    assert b"TaxBridge" in read(web + "/")
    assert b"createRoot" in read(web + "/main.tsx")
    path = "/api/v1/engagements"
    profiles = json.loads(read(web + path))
    assert profiles == json.loads(read(api + path))
    seed = next(p for p in profiles if p["reference"] == "JR-2025")
    workspace = json.loads(read(web + path + "/" + str(seed["id"])))
    assert workspace["state"]["totals"]["bridge"] == "410000.00"
    assert workspace["recognition"] == {
        "income": "4210000.00",
        "expenses": "3800000.00",
        "result": "410000.00",
    }
    print("Ready: Vite, FastAPI, PostgreSQL, JR-2025 and ledger check")
