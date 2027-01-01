"""Parse locally generated authentication logs."""

import argparse
import re
from pathlib import Path

PATTERN = re.compile(
    r"(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) "
    r"user=(?P<username>[\w.-]+) ip=(?P<ip>\d{1,3}(?:\.\d{1,3}){3}) "
    r"status=(?P<status>SUCCESS|FAILED)"
)


def parse_log(path, show_lines=False):
    records = []
    total = malformed = 0
    with Path(path).open(encoding="utf-8") as log:
        for line in log:
            total += 1
            line = line.rstrip("\n")
            if show_lines:
                print(line)
            match = PATTERN.fullmatch(line)
            if match is None:
                malformed += 1
                continue
            records.append(match.groupdict())
    return records, total, malformed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("logfile", nargs="?", type=Path,
                        default=Path(__file__).with_name("sample_auth.log"))
    parser.add_argument("--show-lines", action="store_true", help="Print raw log lines")
    args = parser.parse_args()
    try:
        records, total, malformed = parse_log(args.logfile, args.show_lines)
    except (OSError, UnicodeError) as exc:
        parser.exit(1, f"Cannot read log: {exc}\n")
    success = sum(row["status"] == "SUCCESS" for row in records)
    failed = sum(row["status"] == "FAILED" for row in records)
    print(f"Total lines: {total}\nSuccessful logins: {success}\nFailed logins: {failed}"
          f"\nMalformed lines skipped: {malformed}")


if __name__ == "__main__":
    main()
