from data import players, teams

def bid(player_id):

    if player_id not in players:
        return "Player not found"

    player = players[player_id]

    if player['status'] == "sold":
        return "Player already sold"

    current_bid = player['base_price']
    highest_bidder = None

    print(f"\nPlayer : {player['name']}")
    print(f"Base Price : {current_bid} Cr")

    active = []

    for team_id, info in teams.items():
        if info['purse'] >= current_bid:
            active.append(team_id)

    if len(active) == 0:
        return "No team can buy this player"

    while len(active) > 1:

        for team_id in active[:]:

            print(f"\nCurrent Bid : {current_bid} Cr")
            print(teams[team_id]['name'])

            choice = input("Enter Bid Amount or PASS : ").upper()

            if choice == "PASS":
                active.remove(team_id)

            else:

                amount = int(choice)

                if amount > current_bid and amount <= teams[team_id]['purse']:
                    current_bid = amount
                    highest_bidder = team_id
                else:
                    print("Invalid Bid")

            if len(active) == 1:
                break

    if highest_bidder == None:
        highest_bidder = active[0]

    player['status'] = "sold"
    player['sold_to'] = highest_bidder
    player['sold_price'] = current_bid

    teams[highest_bidder]['purse'] -= current_bid
    teams[highest_bidder]['players'].append(player_id)

    return f"{player['name']} SOLD to {teams[highest_bidder]['name']} for {current_bid} Cr"