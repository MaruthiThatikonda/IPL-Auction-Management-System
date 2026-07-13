from data import teams, players

def view_teams():
    for team_id, info in teams.items():
        print(f"{team_id}. {info['name']} | Purse Left: {info['purse']} Cr | Players Bought: {len(info['players'])}")

def team_summary(team_id):
    if team_id not in teams:
        print("Team not found")
        return

    info = teams[team_id]

    print(f"\nTeam : {info['name']}")
    print(f"Purse Left : {info['purse']} Cr")
    print("Players Bought:")

    if len(info['players']) == 0:
        print("No players bought yet")

    for pid in info['players']:
        p = players[pid]
        print(f"{p['name']} ({p['role']}) - {p['sold_price']} Cr")