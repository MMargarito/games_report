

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

                try:
                    games_list.append(parse_line(line))

                except ValueError:
                    print("value cannot be converted")
                continue

    except FileNotFoundError:
        print("File not Found")

    return games_list

def transform():
    pass

def write():
    pass





def main():
    print(parse_line("2026-12-01,Celtics,104,99"))
    print(parse())


if __name__ == "__main__":
    main()
