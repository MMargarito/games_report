import pytest
from games_report import parse_line, transform

def test_transform():
    games =  [{'date': '2026-12-03', 'opponent': 'Heat', 'knicks': 95, 'opp': 101}, {'date': '2026-12-01', 'opponent': 'Celtics', 'knicks': 104, 'opp': 99}]
    assert transform(games) == [{'date': '2026-12-01', 'opponent': 'Celtics', 'result': 'W', 'margin': 5}, {'date': '2026-12-03', 'opponent': 'Heat', 'result': 'L', 'margin': -6}]
    

def test_parse_line_good():
    assert parse_line("2026-12-01,Celtics,104,99") == {'date': '2026-12-01', 'opponent': 'Celtics', 'knicks': 104, 'opp': 99}

def test_parse_line_bad():
    with pytest.raises(ValueError):
        parse_line("2026-12-01,Celtics,abc,99")

def test_write():
    pass