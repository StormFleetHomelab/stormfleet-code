#!/usr/bin/env python3
"""
Speed-test history collector.

DISCLAIMER: Provided as-is, with no warranty. You are responsible for
your own setup. Back up and test first. No liability for damage, data
loss, or downtime; no support is guaranteed. See NOTICE and LICENSE.
Questions: code@stormrig.net (reviewed as time allows).
"""
import json
import os
import shlex
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HISTORY_FILE = Path(os.environ.get("SPEEDTEST_HISTORY", "history.json"))
KEEP = int(os.environ.get("SPEEDTEST_KEEP", "60"))
COMMAND = os.environ.get(
    "SPEEDTEST_CMD",
    "speedtest --format=json --accept-license --accept-gdpr",
)


def mbps(bytes_per_second):
    return round(float(bytes_per_second) * 8 / 1_000_000, 2)


def main():
    result = subprocess.run(
        shlex.split(COMMAND), capture_output=True, text=True, timeout=180
    )
    if result.returncode != 0:
        print(result.stderr.strip() or "speed test command failed", file=sys.stderr)
        return result.returncode or 1
    raw = json.loads(result.stdout)
    entry = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "download_mbps": mbps(raw["download"]["bandwidth"]),
        "upload_mbps": mbps(raw["upload"]["bandwidth"]),
        "ping_ms": round(float(raw["ping"]["latency"]), 2),
        "jitter_ms": round(float(raw["ping"].get("jitter", 0)), 2),
        "server": raw.get("server", {}).get("name", "unknown"),
    }
    history = []
    if HISTORY_FILE.exists():
        try:
            history = json.loads(HISTORY_FILE.read_text(encoding="utf-8"))
            if not isinstance(history, list):
                history = []
        except (OSError, json.JSONDecodeError):
            history = []
    history.append(entry)
    history = history[-KEEP:]
    HISTORY_FILE.parent.mkdir(parents=True, exist_ok=True)
    tmp = HISTORY_FILE.with_suffix(HISTORY_FILE.suffix + ".tmp")
    tmp.write_text(json.dumps(history, indent=2) + "\n", encoding="utf-8")
    tmp.replace(HISTORY_FILE)
    print(json.dumps(entry))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
