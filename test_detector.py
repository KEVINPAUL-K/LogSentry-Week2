from datetime import datetime, timedelta

from detector import detect


def rows(seconds, users=None):
    start = datetime(2026, 1, 15, 9)
    return [{'timestamp': (start + timedelta(seconds=s)).strftime('%Y-%m-%d %H:%M:%S'),
             'ip': '192.168.1.99', 'username': users[i] if users else 'test',
             'status': 'FAILED'} for i, s in enumerate(seconds)]


def test_burst_unsorted():
    counts, _, alerts, _ = detect(rows([80, 0, 60, 20, 40]))
    assert counts['192.168.1.99'] == 5
    assert alerts['192.168.1.99']['failures'] == 5


def test_spread_over_hour():
    assert not detect(rows([0, 900, 1800, 2700, 3600]))[2]


def test_boundary_and_configuration():
    assert detect(rows([0, 30, 60, 90, 120]))[2]
    assert not detect(rows([0, 30, 60, 90, 121]))[2]
    assert detect(rows([0, 10, 20]), threshold=3, window_seconds=20)[2]


def test_spray_and_success():
    data = rows([0, 10, 20, 30, 40], ['a', 'b', 'c', 'd', 'e'])
    data.append(dict(data[0], status='SUCCESS'))
    counts, _, _, spray = detect(data)
    assert counts['192.168.1.99'] == 5
    assert spray['192.168.1.99']['users'] == 5
