def points_by_team(scores, teams):
    result = {}
    for team in teams:
        total = 0
        for player in teams[team]:
            total += scores[player]
        result[team] = total
    return result


def main():
    scores = {}
    teams = {}

    with open("players.txt") as file:
        for line in file:
            fields = line.split()
            if len(fields) == 0:
                continue    
            name = fields[0]
            team = fields[2]
            scores[name] = int(fields[1])
            if team not in teams:
                teams[team] = []
            teams[team].append(name)

    print("Scores:", scores)
    print("Teams:", teams)
    print("Points by team:", points_by_team(scores, teams))


if __name__ == "__main__":
    main()
