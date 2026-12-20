
import csv
import sys
from pathlib import Path

path = str(Path.cwd()) + "/games_report.csv"

def parse_line(line: str) -> dict:
    date, opponent, knicks, opp = line.strip().split(",")
    return {
        "date": date,
        "opponent": opponent,
        "knicks": int(knicks),
        "opp": int(opp)
    }


def parse():
    games_list = []

    try:
        with open("games.txt", mode="r") as games:
            
            for line in games:
                if "#" in line:
                    continue
                elif line.strip() == "":
                    continue
                else:

                    try:
                        games_list.append(parse_line(line))

                    except ValueError as e:
                        print(f"{e}", file=sys.stderr)
                    continue

    except FileNotFoundError:
        print("File not Found")

    return games_list

def transform(games: list[dict]) -> list[dict]:
    new_list = []
    
    for game in games:
        margin = game['knicks'] - game['opp']
        if margin > 0 :
            result = "W"
        elif margin < 0 :
            result = "L"
        else:
            result = "Tie"

        new_list.append({'date': game["date"], "opponent":game["opponent"], "result": result, "margin": margin})
    sorted_list = sorted(new_list, key=lambda x: x["date"], reverse=True)
    
    return sorted_list

def write(rows: list[dict], path:str) -> None:

    with open(path, mode="w", newline="") as games_csv:
        fieldnames = ["date", "opponent", "result", "margin"]
        writer = csv.DictWriter(games_csv, fieldnames=fieldnames)

        writer.writeheader()
        for row in rows:
            writer.writerow(row) 

def main():
    parsed = parse()
    transformed = transform(parsed)
    write(transformed, path)


if __name__ == "__main__":
    main()
