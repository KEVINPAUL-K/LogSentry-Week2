"""Generate a deterministic, fictional authentication log for practice."""
from datetime import datetime, timedelta
from pathlib import Path

start = datetime(2026, 1, 15, 9, 0)
users = ("anika", "arun", "divya", "kavin", "meera")
lines = []
for i in range(50):
    stamp = start + timedelta(seconds=30 * i)
    status = "FAILED" if i % 4 == 0 else "SUCCESS"
    lines.append(f"{stamp:%Y-%m-%d %H:%M:%S} user={users[i % 5]} "
                 f"ip=192.168.1.{10 + i % 5} status={status}")
lines.append("MALFORMED example missing fields")
Path(__file__).with_name("sample_auth.log").write_text("\n".join(lines) + "\n", encoding="utf-8")
