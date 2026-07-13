from data import players, teams

def view_players():

    for player_id, info in players.items():

        if info['status'] == "sold":
            status = f"SOLD to {teams[info['sold_to']]['name']} for {info['sold_price']} Cr"
        else:
            status = "UNSOLD"

        print(f"{player_id}. {info['name']} ({info['role']}) | Base Price: {info['base_price']} Cr | {status}")