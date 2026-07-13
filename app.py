from team import view_teams
from team import team_summary
from player import view_players
from auction import bid
from summary import unsold_list

# main
if __name__ == "__main__":

    print("Welcome to IPL Auction Management System")

    while True:

        print("\nIPL Auction Menu")
        print("1. View Teams")
        print("2. View Players")
        print("3. Start Bid")
        print("4. Team Summary")
        print("5. Unsold Players")
        print("6. Exit")

        choice = int(input("Enter Your Choice : "))

        if choice == 1:
            view_teams()

        elif choice == 2:
            view_players()

        elif choice == 3:
            player = int(input("Enter Player ID : "))
            res = bid(player)
            print(res)

        elif choice == 4:
            team = int(input("Enter Team ID : "))
            team_summary(team)

        elif choice == 5:
            res = unsold_list()
            print(res)

        elif choice == 6:
            print("Thank You For Using IPL Auction Management System")
            break

        else:
            print("Choose Option Between 1 to 6")