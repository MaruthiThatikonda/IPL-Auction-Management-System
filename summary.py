from data import players

def unsold_list():

    names = []

    for p in players.values():
        if p['status'] == "unsold":
            names.append(p['name'])

    if len(names) == 0:
        return "No unsold players remaining"

    return "Unsold Players : " + ", ".join(names)