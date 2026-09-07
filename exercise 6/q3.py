# Import the tkinter library for creating the GUI.
import tkinter as tk

# Import messagebox for displaying popup messages.
from tkinter import messagebox


# Create a class named NumberGame.
class NumberGame:


    # Step 1: Initialize the Number Guessing game.
    def __init__(self, root):

        # Step 2: Store the main window.
        self.root = root

        # Step 3: Set the title of the window.
        self.root.title("Number Guessing AI")


        # Step 4: Set the lowest possible number.
        self.low = 1


        # Step 5: Set the highest possible number.
        self.high = 100


        # Step 6: Create a variable to store
        # the computer's current guess.
        self.guess = None


        # Step 7: Create a label to tell the user
        # to think of a number.
        tk.Label(

            # Specify the parent window.
            root,

            # Display the instruction.
            text="Think of a number from 1 to 100",

            # Set the font style and size.
            font=("Arial", 18, "bold")

        # Step 8: Display the instruction label.
        ).pack(pady=20)


        # Step 9: Create a label to display
        # the computer's current guess.
        self.display = tk.Label(

            # Specify the parent window.
            root,

            # Initially keep the display empty.
            text="",

            # Set the font size.
            font=("Arial", 30)
        )


        # Step 10: Display the guess label.
        self.display.pack(pady=20)


        # Step 11: Create a frame to hold
        # the Higher, Correct and Lower buttons.
        frame = tk.Frame(root)


        # Step 12: Display the frame.
        frame.pack()


        # Step 13: Create the Higher button.
        tk.Button(

            # Specify the frame as parent.
            frame,

            # Set the button text.
            text="Higher",

            # Set the width of the button.
            width=12,

            # Call the higher function when clicked.
            command=self.higher

        # Step 14: Place the button in row 0,
        # column 0.
        ).grid(

            row=0,

            column=0,

            # Add horizontal spacing.
            padx=5
        )


        # Step 15: Create the Correct button.
        tk.Button(

            # Specify the frame as parent.
            frame,

            # Set the button text.
            text="Correct",

            # Set the button width.
            width=12,

            # Call the correct function when clicked.
            command=self.correct

        # Step 16: Place the button in row 0,
        # column 1.
        ).grid(

            row=0,

            column=1,

            # Add horizontal spacing.
            padx=5
        )


        # Step 17: Create the Lower button.
        tk.Button(

            # Specify the frame as parent.
            frame,

            # Set the button text.
            text="Lower",

            # Set the button width.
            width=12,

            # Call the lower function when clicked.
            command=self.lower

        # Step 18: Place the button in row 0,
        # column 2.
        ).grid(

            row=0,

            column=2,

            # Add horizontal spacing.
            padx=5
        )


        # Step 19: Create a New Game button.
        tk.Button(

            # Specify the main window as parent.
            root,

            # Set the button text.
            text="New Game",

            # Call the reset function when clicked.
            command=self.reset

        # Step 20: Display the New Game button.
        ).pack(pady=20)


        # Step 21: Make the first guess.
        self.make_guess()


    # -----------------------------------
    # Make a guess
    # -----------------------------------


    # Step 1: Define a function for the
    # computer to make a guess.
    def make_guess(self):


        # Step 2: Check whether there is
        # a valid range remaining.
        if self.low <= self.high:


            # Step 3: Calculate the middle value
            # between the lowest and highest values.
            self.guess = (

                self.low + self.high

            ) // 2


            # Step 4: Display the computer's guess.
            self.display["text"] = str(self.guess)


        # Step 5: If the lower value becomes
        # greater than the higher value,
        # the user's answers are inconsistent.
        else:

            # Step 6: Display an error message.
            messagebox.showerror(

                # Set the popup title.
                "Error",

                # Display the error message.
                "Your answers are inconsistent."
            )


    # -----------------------------------
    # Higher
    # -----------------------------------


    # Step 1: Define the function that is called
    # when the user says the number is higher.
    def higher(self):


        # Step 2: Remove the current guess
        # and all smaller numbers.
        self.low = self.guess + 1


        # Step 3: Make a new guess using
        # the updated range.
        self.make_guess()


    # -----------------------------------
    # Lower
    # -----------------------------------


    # Step 1: Define the function that is called
    # when the user says the number is lower.
    def lower(self):


        # Step 2: Remove the current guess
        # and all larger numbers.
        self.high = self.guess - 1


        # Step 3: Make a new guess using
        # the updated range.
        self.make_guess()


    # -----------------------------------
    # Correct
    # -----------------------------------


    # Step 1: Define the function that is called
    # when the computer guesses the correct number.
    def correct(self):


        # Step 2: Display a popup showing
        # the number that was found.
        messagebox.showinfo(

            # Set the popup title.
            "Game",

            # Display the correct number.
            f"I found your number: {self.guess}"
        )


        # Step 3: Start a new game.
        self.reset()


    # -----------------------------------
    # Reset Game
    # -----------------------------------


    # Step 1: Define a function to reset
    # the game.
    def reset(self):


        # Step 2: Reset the lowest value to 1.
        self.low = 1


        # Step 3: Reset the highest value to 100.
        self.high = 100


        # Step 4: Make a new first guess.
        self.make_guess()


# ---------------------------------------
# Main Program
# ---------------------------------------


# Step 1: Create the main Tkinter window.
root = tk.Tk()


# Step 2: Create an object of the NumberGame class.
game = NumberGame(root)


# Step 3: Start the Tkinter event loop.
# The window remains active until closed.
root.mainloop()