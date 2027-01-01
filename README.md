# LogSentry — Week 2

A standalone Python project for detecting repeated failed logins in generated authentication logs.

## Run

```bash
python week2.py
python week2.py path/to/auth.log
python logsentry.py --show-lines
python -m pip install pytest
python -m pytest -v
```

The sample contains 57 lines, including one malformed line. The detector flags `192.168.1.99` after five failures between 10:00:00 and 10:01:20. It also flags five distinct usernames in that window as possible password spraying.

## Detection rule

`detector.py` sorts failed events by timestamp and maintains a sliding window for each IP. Change `FAILURE_THRESHOLD` and `WINDOW_SECONDS` in that file to configure the rule. Both window endpoints are included. The first qualifying window per IP produces an alert. `SPRAY_USER_THRESHOLD` controls the distinct-user rule.

`week2.py` prints the top five IPs and users by total failures, followed by flagged IPs. `generate_week2.py` regenerates the fictional sample from `sample_auth.log`.

## Ethics and legal use

Only analyse logs from systems you own or have written permission to use. Unauthorized scanning or attacks are illegal. The included logs are fictional and the project makes no network requests.

## Demo

![Week 2 detector output](03-week2-detection.png)
