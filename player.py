from data import players, teams

# view players function
def view_players():

    for player in players:

        if players[player]['status'] == "sold":

            print(player, ".", players[player]['name'], "(",
                  players[player]['role'], ")", "| Base Price :",
                  players[player]['base_price'], "Cr | SOLD to",
                  teams[players[player]['sold_to']]['name'], "for",
                  players[player]['sold_price'], "Cr")

        else:

            print(player, ".", players[player]['name'], "(",
                  players[player]['role'], ")", "| Base Price :",
                  players[player]['base_price'], "Cr | UNSOLD")