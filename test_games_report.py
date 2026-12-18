import pytest
from games_report import parse_line

def test_transform():
    pass

def test_parse_line_good():
    assert parse_line("2026-12-01,Celtics,104,99") == {'date': '2026-12-01', 'opponent': 'Celtics', 'knicks': 104, 'opp': 99}

def test_parse_line_bad():
    with pytest.raises(ValueError):
        parse_line("2026-12-01,Celtics,abc,99")

def test_write():
    pass