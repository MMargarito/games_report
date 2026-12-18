


def parse():
    games_list = []

    try:
        with open("games.txt", mode="r") as games:
            for line in games:
                if "#" in line:
                    continue
                clean_line = line.strip("\n").split(",")
                

                games_list.append(parsed)
                print(parsed)



     
    except FileNotFoundError:
        print("File not Found")

    return games_list

def transform():
    pass

def write():
    pass





def main():
    print(parse())


if __name__ == "__main__":
    main()
