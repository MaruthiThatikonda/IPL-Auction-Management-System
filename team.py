from data import teams, players

# view teams function
def view_teams():

    for team in teams:

        print(team, ".", teams[team]['name'],
              "| Purse Left :", teams[team]['purse'],
              "Cr | Players Bought :", len(teams[team]['players']))


# team summary function
def team_summary(team):

    if team not in teams:
        print("Team Not Found")
        return

    print("Team :", teams[team]['name'])
    print("Purse Left :", teams[team]['purse'], "Cr")
    print("Players Bought :")

    if len(teams[team]['players']) == 0:
        print("No Players Bought Yet")
        return

    for player in teams[team]['players']:

        print(players[player]['name'], "(",
              players[player]['role'], ") -",
              players[player]['sold_price'], "Cr")