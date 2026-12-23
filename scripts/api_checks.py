"""Check the Mesa Sandbox airline API against the seed records.

Set the key first (PowerShell):  $env:MESA_API_KEY = "YOUR_KEY"
Read-only checks:                python scripts/api_checks.py
Also rebook and refund:          python scripts/api_checks.py --write

Results go to evals/api-results.json. The key is never saved or printed.
The X-Mesa-Soft-Errors header is not sent, so real status codes show here.
"""
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime
from pathlib import Path

BASE = "https://api-production-ace1b4c4.up.railway.app/v1/airline"
OUT = Path(__file__).resolve().parent.parent / "evals" / "api-results.json"

# name, method, path, params, expected status, text the reply must contain
READ_CHECKS = [
    ("Sharma booking", "GET", "/bookings", {"pnr": "SB7K2P", "last_name": "Sharma"}, 200, ["6E 451"]),
    ("Gupta booking", "GET", "/bookings", {"pnr": "SB8M4Q", "last_name": "Gupta"}, 200, ["6E 221"]),
    ("Das booking", "GET", "/bookings", {"pnr": "SB3D6W", "last_name": "Das"}, 200, ["6E 610"]),
    ("Wrong last name", "GET", "/bookings", {"pnr": "SB7K2P", "last_name": "Kumar"}, 404, ["BOOKING_NOT_FOUND"]),
    ("Unknown PNR", "GET", "/bookings", {"pnr": "SB0000", "last_name": "Sharma"}, 404, ["BOOKING_NOT_FOUND"]),
    ("Sharma options", "GET", "/alternatives", {"pnr": "SB7K2P"}, 200, ["6E 453", "6E 457", "6E 455"]),
    ("Gupta options", "GET", "/alternatives", {"pnr": "SB8M4Q"}, 200, ["6E 225"]),
    ("Das options", "GET", "/alternatives", {"pnr": "SB3D6W"}, 200, ["6E 612", "6E 614"]),
]
WRITE_CHECKS = [
    ("Rebook Sharma OPT-1", "POST", "/rebook", {"pnr": "SB7K2P", "option_id": "OPT-1"}, 200, ["6E 453", "14C"]),
    ("Rebook full flight", "POST", "/rebook", {"pnr": "SB8M4Q", "option_id": "OPT-1"}, 409, ["OPTION_FULL"]),
    ("Rebook unknown option", "POST", "/rebook", {"pnr": "SB7K2P", "option_id": "OPT-99"}, 404, ["OPTION_NOT_FOUND"]),
    ("Refund Das", "POST", "/refund", {"pnr": "SB3D6W"}, 200, ["RF-9698"]),
]


def call(method, path, params, key):
    url, body = BASE + path, None
    headers = {"Authorization": "Bearer " + key, "User-Agent": "api-checks"}
    if method == "GET":
        url += "?" + urllib.parse.urlencode(params)
    else:
        body = json.dumps(params).encode()
        headers["Content-Type"] = "application/json"
    request = urllib.request.Request(url, data=body, headers=headers, method=method)
    start = time.perf_counter()
    try:
        with urllib.request.urlopen(request, timeout=15) as reply:
            status, text = reply.status, reply.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as err:
        status, text = err.code, err.read().decode("utf-8", "replace")
    except (urllib.error.URLError, TimeoutError) as err:
        status, text = None, "Connection failed: " + str(err)
    return status, text, round((time.perf_counter() - start) * 1000)


def main():
    key = os.environ.get("MESA_API_KEY", "").strip()
    if not key:
        sys.exit("Set MESA_API_KEY first.")
    write = "--write" in sys.argv[1:]
    results = []
    for name, method, path, params, want, needles in READ_CHECKS + (WRITE_CHECKS if write else []):
        status, text, ms = call(method, path, params, key)
        text = text.replace(key, "[key removed]")
        missing = [n for n in needles if n not in text]
        ok = status == want and not missing
        try:
            reply = json.loads(text)
        except ValueError:
            reply = text[:500]
        results.append({
            "check": name, "request": method + " " + path, "params": params,
            "expected_status": want, "actual_status": status,
            "missing_text": missing, "pass": ok, "api_ms": ms, "reply": reply,
        })
        print(f"{'PASS' if ok else 'FAIL'}  {name}: {status} (expected {want}), {ms} ms")
    passed = sum(r["pass"] for r in results)
    OUT.write_text(json.dumps({
        "run_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "write_checks_included": write, "passed": passed, "total": len(results),
        "note": "api_ms is API time only, not the agent's reply delay on a call.",
        "results": results,
    }, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"{passed} of {len(results)} passed. Saved to {OUT}")
    sys.exit(0 if passed == len(results) else 1)


if __name__ == "__main__":
    main()
