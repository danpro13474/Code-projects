import pandas as pd
import matplotlib.pyplot as plt
# CSV File of the leaderboard
df = pd.read_csv('leaderboard.csv')
# These are the options for the user to choose which will have an index of 1 to 4
options = ["View Leaderboard", "Search players", "Add/Update score", "Filter by game"]
options_series = pd.Series(options, index=["One", "Two", "Three", "Four"])

while True:
    # Greeting message
    print("------WELCOME------")
    print()
    print("Here is a list of options to choose:")
    print()
    # List of options is shown
    print(options_series)
    print()
    # User is asked to enter an option of 1 to 4
    select_option = input("Please select an option (One to Four) or type 'exit' to quit: ").strip().capitalize()
    print()
    # If user types in exit then they will leave the program so While True becomes False
    if select_option == "Exit":
        print("Exiting Program. . . .")
        break
    # Logical operator "in" is used to see if the user has selected a valid option
    elif select_option in options_series.index:
        chosen_action = options_series[select_option]
        print()
        print(f"You selected: {chosen_action} ({select_option}), valid choice")
        print()
    else:
        print(f"Invalid choice '{select_option}', please try again")
        print()

    # Option one is to view the leaderboard so the dataframe will be printed
    if select_option == "One":
        print()
        print(df)
        print()
    # Option two is to search for players in the leaderboard
    elif select_option == "Two":
        print()
        print("Here is a list of players in the leaderboard")
        print()
        print(df["Player"])
        print()
        player = input("Please type in the player you want to filter in the leaderboard: ").capitalize().strip()
        print()
        matches = df.loc[df["Player"] == player]
        if matches.empty:
            print()
            print(f"{player} not found, please come back and try again later.")
            print()
        else:
            print(matches)
            print()
    # Option 3 is to add/update the score of the players points
    elif select_option == "Three":
        print(df[["Player", "Game", "Score"]])
        print()
        player = input("Enter the player that you want to change from the list: ").strip().capitalize()
        print()
        print(df[["Player" ,"Game"]])
        print()
        game = input("Enter the game of the player: ")
        print()
        condition = (df["Player"] == player) & (df["Game"] == game)
        matches = df.loc[condition]
        if matches.empty:
            print(f"{player} and {game} not found, come back later to try again.")
            print()
            continue
        else:
            print(matches)
            print()
        try:
            score = int(input("Enter the amount you want to add unto the score: "))
            print()
        except ValueError:
            print("Invalid score, please come back to try again")
            print()
            continue
        
        df.loc[condition, "Score"] = df.loc[condition, "Score"] + score
        print()
        print(f"{player} new score is {df.loc[condition, 'Score']}")
        # to_csv is used so that the new points can be saved 
        df.to_csv("leaderboard.csv", index=False)
        
    # Option 4 is to allow the user to filter by game 
    elif select_option == "Four":
        print()
        print(df)
        print()
        game = input("Enter the game you want to filter: ").strip().capitalize()
        print()
        matches = df.loc[df["Game"] == game]

        if matches.empty:
            print(f"{game} not available, please come back and try again.")
            print()
            continue
        else:
            print()
            print(matches)
            break

  