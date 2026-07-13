from data import players, teams

# bid function
def bid(player_id):

    if player_id not in players:
        return "Player Not Found"

    if players[player_id]['status'] == "sold":
        return "Player Already Sold"

    current_bid = players[player_id]['base_price']
    winner = 0

    print("Player Name :", players[player_id]['name'])
    print("Base Price :", current_bid, "Cr")

    bid_teams = []

    for team in teams:
        if teams[team]['purse'] >= current_bid:
            bid_teams.append(team)

    if len(bid_teams) == 0:
        return "No Team Has Enough Purse"

    while len(bid_teams) > 1:

        i = 0

        while i < len(bid_teams):

            team = bid_teams[i]

            print("Current Bid :", current_bid, "Cr")
            print("Team :", teams[team]['name'])

            choice = input("Enter Bid Amount or PASS : ")

            if choice.upper() == "PASS":
                bid_teams.remove(team)

            else:

                amount = int(choice)

                if amount > current_bid:

                    if amount <= teams[team]['purse']:
                        current_bid = amount
                        winner = team
                    else:
                        print("Not Enough Purse")

                else:
                    print("Invalid Bid")

            if len(bid_teams) == 1:
                break

            i = i + 1

    if winner == 0:
        winner = bid_teams[0]

    players[player_id]['status'] = "sold"
    players[player_id]['sold_to'] = winner
    players[player_id]['sold_price'] = current_bid

    teams[winner]['purse'] = teams[winner]['purse'] - current_bid
    teams[winner]['players'].append(player_id)

    return players[player_id]['name'] + " Sold To " + teams[winner]['name'] + " For " + str(current_bid) + " Cr"