from team import view_teams, team_summary
from player import view_players
from auction import bid
from summary import unsold_list

print("Welcome to IPL Auction Management System")

while True:

    print("\nIPL Auction Menu")
    print("1. View Teams")
    print("2. View Players")
    print("3. Start Bid")
    print("4. Team Summary")
    print("5. Unsold Players")
    print("6. Exit")

    choice = int(input("Enter Choice : "))

    if choice == 1:
        view_teams()

    elif choice == 2:
        view_players()

    elif choice == 3:
        pid = int(input("Enter Player ID : "))
        print(bid(pid))

    elif choice == 4:
        tid = int(input("Enter Team ID : "))
        team_summary(tid)

    elif choice == 5:
        print(unsold_list())

    elif choice == 6:
        print("Thank You...")
        break

    else:
        print("Invalid Choice")