# Import the tkinter library for creating the GUI.
import tkinter as tk

# Import random for selecting a random move.
import random

# Import Counter to count how many times
# each move appears in the player's history.
from collections import Counter


# Create a class named RPS for the
# Rock-Paper-Scissors game.
class RPS:


    # Step 1: Initialize the game.
    def __init__(self, root):

        # Step 2: Store the main window.
        self.root = root

        # Step 3: Set the title of the window.
        self.root.title("Rock Paper Scissors")


        # Step 4: Create an empty list to store
        # the history of the player's moves.
        self.history = []


        # Step 5: Set the player's initial score to 0.
        self.player_score = 0


        # Step 6: Set the computer's initial score to 0.
        self.computer_score = 0


        # Step 7: Create a title label for the game.
        tk.Label(

            # Specify the parent window.
            root,

            # Set the title text.
            text="ROCK PAPER SCISSORS",

            # Set the font style and size.
            font=("Arial", 22, "bold")

        # Step 8: Display the title with vertical padding.
        ).pack(pady=20)


        # Step 9: Create a label to display
        # the moves and the result.
        self.result = tk.Label(

            # Specify the parent window.
            root,

            # Display the initial instruction.
            text="Choose your move",

            # Set the font.
            font=("Arial", 15)
        )


        # Step 10: Display the result label.
        self.result.pack(pady=10)


        # Step 11: Create a frame to hold
        # the Rock, Paper and Scissors buttons.
        frame = tk.Frame(root)


        # Step 12: Display the frame.
        frame.pack()


        # Step 13: Go through each possible move.
        for move in ["Rock", "Paper", "Scissors"]:


            # Step 14: Create a button for each move.
            tk.Button(

                # Specify the frame as parent.
                frame,

                # Display the move name on the button.
                text=move,

                # Set the width of the button.
                width=12,

                # When clicked, call the play function
                # and pass the selected move.
                command=lambda m=move: self.play(m)

            # Step 15: Display buttons horizontally.
            ).pack(

                # Place buttons from left to right.
                side="left",

                # Add horizontal spacing.
                padx=5
            )


        # Step 16: Create a label to display
        # the player and computer scores.
        self.score = tk.Label(

            # Specify the parent window.
            root,

            # Set the initial score.
            text="You: 0    Computer: 0",

            # Set the font.
            font=("Arial", 14)
        )


        # Step 17: Display the score label.
        self.score.pack(pady=20)


    # -----------------------------------
    # Play the game
    # -----------------------------------


    # Step 1: Define a function that is called
    # whenever the player selects a move.
    def play(self, player):


        # Step 2: Store the player's selected move
        # in the history list.
        self.history.append(player)


        # Step 3: Ask the computer to predict
        # and select its move using the heuristic.
        computer = self.predict_move()


        # Step 4: Determine the winner by comparing
        # the player and computer moves.
        winner = self.get_winner(
            player,
            computer
        )


        # Step 5: Check whether the player won.
        if winner == "player":

            # Step 6: Increase the player's score by 1.
            self.player_score += 1

            # Step 7: Store the result message.
            text = "You Win!"


        # Step 8: Check whether the computer won.
        elif winner == "computer":

            # Step 9: Increase the computer's score by 1.
            self.computer_score += 1

            # Step 10: Store the result message.
            text = "Computer Wins!"


        # Step 11: If neither player wins,
        # the game is a draw.
        else:

            # Step 12: Store the draw message.
            text = "Draw!"


        # Step 13: Display the selected moves
        # and the result.
        self.result["text"] = (

            # Display the player's move.
            f"You: {player}\n"

            # Display the computer's move.
            f"Computer: {computer}\n\n"

            # Display the winner.
            f"{text}"
        )


        # Step 14: Update and display the scores.
        self.score["text"] = (

            # Display the player's score.
            f"You: {self.player_score}    "

            # Display the computer's score.
            f"Computer: {self.computer_score}"
        )


    # -----------------------------------
    # Frequency Heuristic
    # -----------------------------------


    # Step 1: Define a function to predict
    # the player's likely move.
    def predict_move(self):


        # Step 2: Check whether there are fewer
        # than 3 moves in the player's history.
        if len(self.history) < 3:


            # Step 3: If there is not enough history,
            # select a random move.
            return random.choice(

                # Choose randomly from the three moves.
                ["Rock", "Paper", "Scissors"]
            )


        # Step 4: Count how many times each move
        # appears in the player's history.
        counts = Counter(self.history)


        # Step 5: Find the move that occurs
        # most frequently.
        predicted = counts.most_common(1)[0][0]


        # Step 6: If the predicted player move
        # is Rock, choose Paper to beat Rock.
        if predicted == "Rock":
            return "Paper"


        # Step 7: If the predicted player move
        # is Paper, choose Scissors to beat Paper.
        if predicted == "Paper":
            return "Scissors"


        # Step 8: If the predicted player move
        # is Scissors, choose Rock to beat Scissors.
        return "Rock"


    # -----------------------------------
    # Determine winner
    # -----------------------------------


    # Step 1: Define a function to determine
    # who wins the game.
    def get_winner(self, p, c):


        # Step 2: Check whether both players
        # selected the same move.
        if p == c:

            # Step 3: Return draw.
            return "draw"


        # Step 4: Check all conditions where
        # the player wins.
        if (

            # Rock defeats Scissors.
            (p == "Rock" and c == "Scissors")

            or

            # Paper defeats Rock.
            (p == "Paper" and c == "Rock")

            or

            # Scissors defeats Paper.
            (p == "Scissors" and c == "Paper")
        ):

            # Step 5: Return player as the winner.
            return "player"


        # Step 6: If it is not a draw and
        # the player did not win,
        # the computer wins.
        return "computer"


# ---------------------------------------
# Main Program
# ---------------------------------------


# Step 1: Create the main Tkinter window.
root = tk.Tk()


# Step 2: Create an object of the RPS class.
game = RPS(root)


# Step 3: Start the Tkinter event loop.
# The window remains active until closed.
root.mainloop()