"""Detect repeated failed authentication events in local parsed logs."""
from collections import Counter, defaultdict, deque
from datetime import datetime, timedelta

FAILURE_THRESHOLD = 5
WINDOW_SECONDS = 120
SPRAY_USER_THRESHOLD = 5


def detect(records, threshold=FAILURE_THRESHOLD, window_seconds=WINDOW_SECONDS):
    """Return failure totals and the first qualifying window for each IP.

    Both endpoints of the time window are included. Invalid timestamps are skipped.
    """
    if threshold < 1 or window_seconds < 1:
        raise ValueError('Threshold and window must be positive')
    events = []
    for row in records:
        if row.get('status') != 'FAILED':
            continue
        try:
            stamp = datetime.strptime(row['timestamp'], '%Y-%m-%d %H:%M:%S')
            events.append((stamp, row['ip'], row['username']))
        except (KeyError, ValueError, TypeError):
            continue
    events.sort()
    counts = Counter(ip for _, ip, _ in events)
    user_counts = Counter(user for _, _, user in events)
    windows = defaultdict(deque)
    alerts = {}
    spray = {}
    duration = timedelta(seconds=window_seconds)
    for stamp, ip, user in events:
        queue = windows[ip]
        while queue and stamp - queue[0][0] > duration:
            queue.popleft()
        queue.append((stamp, user))
        if len(queue) >= threshold and ip not in alerts:
            alerts[ip] = {'start': queue[0][0].isoformat(' '),
                          'end': stamp.isoformat(' '), 'failures': len(queue)}
        distinct = len({name for _, name in queue})
        if distinct >= SPRAY_USER_THRESHOLD and ip not in spray:
            spray[ip] = {'end': stamp.isoformat(' '), 'users': distinct}
    return counts, user_counts, alerts, spray
