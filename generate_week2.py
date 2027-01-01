"""Create a fictional Week 2 log with a short burst of failures."""
from datetime import datetime, timedelta
from pathlib import Path

root = Path(__file__).parent
lines = (root / 'sample_auth.log').read_text(encoding='utf-8').splitlines()
start = datetime(2026, 1, 15, 10)
for i in range(6):
    stamp = start + timedelta(seconds=i * 20)
    lines.append(f'{stamp:%Y-%m-%d %H:%M:%S} user=demo{i % 5 + 1} '
                 f'ip=192.168.1.99 status=FAILED')
(root / 'sample_week2.log').write_text('\n'.join(lines) + '\n', encoding='utf-8')
