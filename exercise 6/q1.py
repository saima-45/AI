# -*- coding: utf-8 -*-

"""
Created on Sun Aug 30 22:45:27 2026

@author: admin
"""


# Import the tkinter library for creating the GUI.
import tkinter as tk

# Import messagebox for displaying popup messages.
from tkinter import messagebox

# Import random for selecting random moves.
import random


# Create a class named TicTacToe.
class TicTacToe:

    # Step 1: Initialize the Tic-Tac-Toe game.
    def __init__(self, root):

        # Step 2: Store the main window in self.root.
        self.root = root

        # Step 3: Set the title of the window.
        self.root.title("Tic Tac Toe")

        # Step 4: Set the size of the game window.
        self.root.geometry("400x500")

        # Step 5: Create a list of 9 empty positions
        # to represent the Tic-Tac-Toe board.
        self.board = [""] * 9

        # Step 6: Create an empty list to store
        # all the GUI buttons of the board.
        self.buttons = []

        # Step 7: Assign X to the human player.
        self.player = "X"

        # Step 8: Assign O to the computer.
        self.computer = "O"


        # Step 9: Create a title label.
        title = tk.Label(

            # Specify the parent window.
            root,

            # Set the text of the title.
            text="TIC TAC TOE",

            # Set the font style and size.
            font=("Arial", 24, "bold")
        )

        # Step 10: Display the title with vertical padding.
        title.pack(pady=20)


        # Step 11: Create a frame to hold
        # the Tic-Tac-Toe board.
        board_frame = tk.Frame(root)

        # Step 12: Display the board frame.
        board_frame.pack()


        # Step 13: Create 9 buttons for the board.
        for i in range(9):

            # Step 14: Create one button.
            button = tk.Button(

                # Specify the board frame as parent.
                board_frame,

                # Initially keep the button text empty.
                text="",

                # Set the font style and size.
                font=("Arial", 30, "bold"),

                # Set the width of the button.
                width=4,

                # Set the height of the button.
                height=2,

                # When the button is clicked,
                # call player_move with its position.
                command=lambda i=i: self.player_move(i)
            )

            # Step 15: Place the button in a 3 x 3 grid.
            button.grid(

                # Calculate the row number.
                row=i // 3,

                # Calculate the column number.
                column=i % 3,

                # Add horizontal padding.
                padx=3,

                # Add vertical padding.
                pady=3
            )

            # Step 16: Store the button in the buttons list.
            self.buttons.append(button)


        # Step 17: Create a status label.
        self.status = tk.Label(

            # Specify the parent window.
            root,

            # Display the initial game status.
            text="Your turn (X)",

            # Set the font.
            font=("Arial", 14)
        )

        # Step 18: Display the status label.
        self.status.pack(pady=15)


        # Step 19: Create a New Game button.
        new_game = tk.Button(

            # Specify the parent window.
            root,

            # Set the button text.
            text="New Game",

            # Set the font.
            font=("Arial", 12),

            # Call reset_game when the button is clicked.
            command=self.reset_game
        )

        # Step 20: Display the New Game button.
        new_game.pack()


    # -----------------------------------
    # Player move
    # -----------------------------------

    # Step 1: Define the function for the player's move.
    def player_move(self, position):

        # Step 2: Check whether the selected position
        # is already occupied.
        if self.board[position] != "":

            # Step 3: Stop the function if the cell is occupied.
            return


        # Step 4: Put X in the selected board position.
        self.board[position] = self.player

        # Step 5: Display X on the corresponding button.
        self.buttons[position]["text"] = self.player


        # Step 6: Check whether the player has won.
        if self.check_winner(self.player):

            # Step 7: Update the status message.
            self.status["text"] = "You Win!"

            # Step 8: Display a winning popup message.
            messagebox.showinfo(
                "Game Over",
                "Congratulations! You Win!"
            )

            # Step 9: Disable all board buttons.
            self.disable_board()

            # Step 10: Stop the function.
            return


        # Step 11: Check whether all positions are filled.
        if "" not in self.board:

            # Step 12: Update the status message.
            self.status["text"] = "Draw!"

            # Step 13: Display a draw message.
            messagebox.showinfo(
                "Game Over",
                "Game Draw!"
            )

            # Step 14: Stop the function.
            return


        # Step 15: Display that the computer is thinking.
        self.status["text"] = "Computer thinking..."

        # Step 16: Wait for 500 milliseconds
        # and then call computer_move.
        self.root.after(
            500,
            self.computer_move
        )


    # -----------------------------------
    # Computer move
    # -----------------------------------

    # Step 1: Define the function for the computer's move.
    def computer_move(self):

        # Step 2: Find the best move using
        # the heuristic strategy.
        position = self.find_best_move()


        # Step 3: Check whether a valid position exists.
        if position is not None:

            # Step 4: Put O in the selected position.
            self.board[position] = self.computer

            # Step 5: Display O on the corresponding button.
            self.buttons[position]["text"] = self.computer


        # Step 6: Check whether the computer has won.
        if self.check_winner(self.computer):

            # Step 7: Update the status message.
            self.status["text"] = "Computer Wins!"

            # Step 8: Display a losing popup message.
            messagebox.showinfo(
                "Game Over",
                "Computer Wins!"
            )

            # Step 9: Disable all board buttons.
            self.disable_board()

            # Step 10: Stop the function.
            return


        # Step 11: Check whether the board is full.
        if "" not in self.board:

            # Step 12: Update the status message.
            self.status["text"] = "Draw!"

            # Step 13: Display a draw popup message.
            messagebox.showinfo(
                "Game Over",
                "Game Draw!"
            )

            # Step 14: Stop the function.
            return


        # Step 15: Change the status back
        # to the player's turn.
        self.status["text"] = "Your turn (X)"


    # -----------------------------------
    # Simple heuristic AI
    # -----------------------------------

    # Step 1: Define a function to find
    # the best move for the computer.
    def find_best_move(self):


        # Step 2: First priority:
        # Try to find a winning move.
        for i in range(9):

            # Step 3: Check whether the position is empty.
            if self.board[i] == "":

                # Step 4: Temporarily place O.
                self.board[i] = self.computer

                # Step 5: Check whether placing O here
                # makes the computer win.
                if self.check_winner(self.computer):

                    # Step 6: Remove the temporary O.
                    self.board[i] = ""

                    # Step 7: Return this winning position.
                    return i

                # Step 8: Remove the temporary O
                # if it does not result in a win.
                self.board[i] = ""


        # Step 9: Second priority:
        # Block the player's winning move.
        for i in range(9):

            # Step 10: Check whether the position is empty.
            if self.board[i] == "":

                # Step 11: Temporarily place X.
                self.board[i] = self.player

                # Step 12: Check whether the player
                # would win from this position.
                if self.check_winner(self.player):

                    # Step 13: Remove the temporary X.
                    self.board[i] = ""

                    # Step 14: Return this position
                    # so the computer can block it.
                    return i

                # Step 15: Remove the temporary X.
                self.board[i] = ""


        # Step 16: Third priority:
        # Take the center position.
        if self.board[4] == "":

            # Step 17: Return the center position.
            return 4


        # Step 18: Fourth priority:
        # Try to take one of the corners.
        corners = [0, 2, 6, 8]


        # Step 19: Create a list containing
        # all empty corner positions.
        empty_corners = [

            i for i in corners

            if self.board[i] == ""
        ]


        # Step 20: Check whether any corner is available.
        if empty_corners:

            # Step 21: Randomly select an empty corner.
            return random.choice(empty_corners)


        # Step 22: Fifth priority:
        # Find all empty positions.
        empty_positions = [

            i for i in range(9)

            if self.board[i] == ""
        ]


        # Step 23: Check whether any position is available.
        if empty_positions:

            # Step 24: Randomly select an empty position.
            return random.choice(empty_positions)


        # Step 25: Return None if no position is available.
        return None


    # -----------------------------------
    # Check winner
    # -----------------------------------

    # Step 1: Define a function to check
    # whether a player has won.
    def check_winner(self, player):

        # Step 2: Store all possible
        # winning combinations.
        winning_patterns = [

            # Rows
            (0, 1, 2),
            (3, 4, 5),
            (6, 7, 8),

            # Columns
            (0, 3, 6),
            (1, 4, 7),
            (2, 5, 8),

            # Diagonals
            (0, 4, 8),
            (2, 4, 6)
        ]


        # Step 3: Check every winning pattern.
        for pattern in winning_patterns:

            # Step 4: Store the three positions
            # of the current pattern.
            a, b, c = pattern


            # Step 5: Check whether all three
            # positions contain the same player's symbol.
            if (

                self.board[a] == player and

                self.board[b] == player and

                self.board[c] == player
            ):

                # Step 6: Return True if the player wins.
                return True


        # Step 7: Return False if no winning
        # pattern is found.
        return False


    # -----------------------------------
    # Disable board
    # -----------------------------------

    # Step 1: Define a function to disable
    # all the game buttons.
    def disable_board(self):

        # Step 2: Go through every button.
        for button in self.buttons:

            # Step 3: Disable the button.
            button["state"] = "disabled"


    # -----------------------------------
    # Reset game
    # -----------------------------------

    # Step 1: Define a function to start
    # a new game.
    def reset_game(self):

        # Step 2: Create a new empty board.
        self.board = [""] * 9


        # Step 3: Go through every board button.
        for button in self.buttons:

            # Step 4: Remove the text from the button.
            button["text"] = ""

            # Step 5: Enable the button again.
            button["state"] = "normal"


        # Step 6: Reset the status message.
        self.status["text"] = "Your turn (X)"


# ---------------------------------------
# Main program
# ---------------------------------------


# Step 1: Create the main Tkinter window.
root = tk.Tk()


# Step 2: Create an object of the TicTacToe class.
game = TicTacToe(root)


# Step 3: Start the Tkinter event loop.
# The window remains active until it is closed.
root.mainloop()