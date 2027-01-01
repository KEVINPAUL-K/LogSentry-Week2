"""Show repeated failed logins in a local authentication log."""
import argparse
from pathlib import Path

from detector import FAILURE_THRESHOLD, WINDOW_SECONDS, detect
from logsentry import parse_log


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('logfile', nargs='?', type=Path,
                        default=Path(__file__).with_name('sample_week2.log'))
    args = parser.parse_args()
    try:
        records, total, malformed = parse_log(args.logfile)
    except (OSError, UnicodeError) as exc:
        parser.exit(1, f'Cannot read log: {exc}\n')
    counts, users, alerts, spray = detect(records)
    print(f'Lines: {total} | Malformed skipped: {malformed}')
    print(f'Rule: {FAILURE_THRESHOLD} failures within {WINDOW_SECONDS} seconds')
    print('\nTop 5 IPs by total failures')
    for ip, count in counts.most_common(5):
        print(f'  {ip}: {count}')
    print('\nTop 5 users by total failures')
    for user, count in users.most_common(5):
        print(f'  {user}: {count}')
    print('\nFlagged IPs')
    if not alerts:
        print('  None')
    for ip, alert in alerts.items():
        print(f"  {ip}: {alert['failures']} failures, {alert['start']} to {alert['end']}")
    print('\nPossible password spraying')
    if not spray:
        print('  None')
    for ip, alert in spray.items():
        print(f"  {ip}: {alert['users']} distinct users by {alert['end']}")


if __name__ == '__main__':
    main()
