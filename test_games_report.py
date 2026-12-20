import pytest
import csv
from games_report import parse_line, transform, write

def test_transform():
    games =  [{'date': '2026-12-01', 'opponent': 'Celtics', 'knicks': 104, 'opp': 99}, {'date': '2026-12-03', 'opponent': 'Heat', 'knicks': 95, 'opp': 101}]
    assert transform(games) == [{'date': '2026-12-03', 'opponent': 'Heat', 'result': 'L', 'margin': -6}, {'date': '2026-12-01', 'opponent': 'Celtics', 'result': 'W', 'margin': 5}]

def test_transform_empty():
    assert transform([]) == []    

def test_parse_line_good():
    assert parse_line("2026-12-01,Celtics,104,99") == {'date': '2026-12-01', 'opponent': 'Celtics', 'knicks': 104, 'opp': 99}

def test_parse_line_bad():
    with pytest.raises(ValueError):
        parse_line("2026-12-01,Celtics,abc,99")

def test_write(tmp_path):
    rows = [{'date': '2026-12-03', 'opponent': 'Heat', 'result': 'L', 'margin': -6}, {'date': '2026-12-01', 'opponent': 'Celtics', 'result': 'W', 'margin': 5}]
    d = tmp_path / "fake"
    d.mkdir()
    p = d / "fake.csv"
    write(rows, p)

    with open(p, newline="") as f_read:
        reader = csv.DictReader(f_read)
        assert reader.fieldnames == ["date", "opponent", "result", "margin"]
        assert next(reader) == {'date': '2026-12-03', 'opponent': 'Heat', 'result': 'L', 'margin': '-6'}
        assert next(reader) == {'date': '2026-12-01', 'opponent': 'Celtics', 'result': 'W', 'margin': '5'}
        
        
        

    