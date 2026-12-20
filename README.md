# Games Report

A small Python script that turns a plain-text list of Knicks game scores into a CSV report.

## How it works

1. **Parse** – reads `games.txt` (one game per line: `date,opponent,knicks_score,opponent_score`). Lines containing `#` are treated as comments, and malformed lines (e.g. non-numeric scores) are skipped with an error printed to stderr.
2. **Transform** – computes the result (`W`, `L` or `Tie`) and point margin for each game, sorted by date, newest first.
3. **Write** – saves the output to `games_report.csv` in the current directory with the columns `date, opponent, result, margin`.

## Usage

```bash
python games_report.py
```

Run it from the directory containing `games.txt`.

### Example

Input (`games.txt`):

```
# made-up data
2026-12-01,Celtics,104,99
2026-12-03,Heat,95,101
```

Output (`games_report.csv`):

```
date,opponent,result,margin
2026-12-03,Heat,L,-6
2026-12-01,Celtics,W,5
```

## Tests

```bash
uv run pytest
```

Requires Python 3.14+ and pytest (see `pyproject.toml`).
