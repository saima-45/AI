# Import the tkinter library for creating
# the graphical user interface.
import tkinter as tk


# Import random for generating a new
# random position for the target.
import random


# Set the width of the game window.
WIDTH = 600


# Set the height of the game window.
HEIGHT = 400


# Set the number of pixels moved
# in one step.
STEP = 20


# Create a class named CatchGame.
class CatchGame:


    # Step 1: Initialize the Catch the Target game.
    def __init__(self, root):

        # Step 2: Store the main window.
        self.root = root


        # Step 3: Set the title of the window.
        self.root.title("Catch the Target")


        # Step 4: Create a canvas where the
        # player and target will be displayed.
        self.canvas = tk.Canvas(

            # Specify the parent window.
            root,

            # Set the width of the canvas.
            width=WIDTH,

            # Set the height of the canvas.
            height=HEIGHT,

            # Set the background color.
            bg="white"
        )


        # Step 5: Display the canvas.
        self.canvas.pack()


        # Step 6: Set the initial X-coordinate
        # of the player.
        self.player_x = 100


        # Step 7: Set the initial Y-coordinate
        # of the player.
        self.player_y = 200


        # Step 8: Set the initial X-coordinate
        # of the target.
        self.target_x = 500


        # Step 9: Set the initial Y-coordinate
        # of the target.
        self.target_y = 200


        # Step 10: Set the initial score to 0.
        self.score = 0


        # Step 11: Create the player as a rectangle.
        self.player = self.canvas.create_rectangle(

            # Set the left X-coordinate.
            self.player_x,

            # Set the top Y-coordinate.
            self.player_y,

            # Set the right X-coordinate.
            self.player_x + 30,

            # Set the bottom Y-coordinate.
            self.player_y + 30
        )


        # Step 12: Create the target as an oval.
        self.target = self.canvas.create_oval(

            # Set the left X-coordinate.
            self.target_x,

            # Set the top Y-coordinate.
            self.target_y,

            # Set the right X-coordinate.
            self.target_x + 25,

            # Set the bottom Y-coordinate.
            self.target_y + 25
        )


        # Step 13: Create a label to display
        # instructions and the score.
        self.info = tk.Label(

            # Specify the parent window.
            root,

            # Display the game instruction.
            text="Use arrow keys to catch the target",

            # Set the font.
            font=("Arial", 14)
        )


        # Step 14: Display the information label.
        self.info.pack()


        # Step 15: Connect the Left Arrow key
        # with the left movement function.
        root.bind("<Left>", self.left)


        # Step 16: Connect the Right Arrow key
        # with the right movement function.
        root.bind("<Right>", self.right)


        # Step 17: Connect the Up Arrow key
        # with the up movement function.
        root.bind("<Up>", self.up)


        # Step 18: Connect the Down Arrow key
        # with the down movement function.
        root.bind("<Down>", self.down)


        # Step 19: Start the AI movement of the target.
        self.ai_move()


    # -----------------------------------
    # Move Player Left
    # -----------------------------------


    # Step 1: Define the function for moving
    # the player to the left.
    def left(self, event):

        # Step 2: Decrease the player's X-coordinate.
        self.player_x -= STEP


        # Step 3: Update the player's position.
        self.update_player()


    # -----------------------------------
    # Move Player Right
    # -----------------------------------


    # Step 1: Define the function for moving
    # the player to the right.
    def right(self, event):

        # Step 2: Increase the player's X-coordinate.
        self.player_x += STEP


        # Step 3: Update the player's position.
        self.update_player()


    # -----------------------------------
    # Move Player Up
    # -----------------------------------


    # Step 1: Define the function for moving
    # the player upward.
    def up(self, event):

        # Step 2: Decrease the player's Y-coordinate.
        self.player_y -= STEP


        # Step 3: Update the player's position.
        self.update_player()


    # -----------------------------------
    # Move Player Down
    # -----------------------------------


    # Step 1: Define the function for moving
    # the player downward.
    def down(self, event):

        # Step 2: Increase the player's Y-coordinate.
        self.player_y += STEP


        # Step 3: Update the player's position.
        self.update_player()


    # -----------------------------------
    # Update Player Position
    # -----------------------------------


    # Step 1: Define a function to update
    # the player's position on the canvas.
    def update_player(self):


        # Step 2: Keep the player's X-coordinate
        # within the left and right boundaries.
        self.player_x = max(

            # The minimum allowed X-coordinate.
            0,

            # Select the smaller value so that
            # the player does not cross the right boundary.
            min(
                WIDTH - 30,
                self.player_x
            )
        )


        # Step 3: Keep the player's Y-coordinate
        # within the top and bottom boundaries.
        self.player_y = max(

            # The minimum allowed Y-coordinate.
            0,

            # Select the smaller value so that
            # the player does not cross the bottom boundary.
            min(
                HEIGHT - 30,
                self.player_y
            )
        )


        # Step 4: Update the position of the
        # player rectangle on the canvas.
        self.canvas.coords(

            # Specify which object to move.
            self.player,

            # Set the new left X-coordinate.
            self.player_x,

            # Set the new top Y-coordinate.
            self.player_y,

            # Set the new right X-coordinate.
            self.player_x + 30,

            # Set the new bottom Y-coordinate.
            self.player_y + 30
        )


    # -----------------------------------
    # AI Target Movement
    # -----------------------------------


    # Step 1: Define the function that controls
    # the target using a movement heuristic.
    def ai_move(self):


        # Step 2: Heuristic:
        # Move the target toward the player's
        # current horizontal position.


        # Step 3: Check whether the target is
        # to the left of the player.
        if self.target_x < self.player_x:

            # Step 4: Move the target right.
            self.target_x += STEP


        # Step 5: Check whether the target is
        # to the right of the player.
        elif self.target_x > self.player_x:

            # Step 6: Move the target left.
            self.target_x -= STEP


        # Step 7: Check whether the target is
        # above the player.
        if self.target_y < self.player_y:

            # Step 8: Move the target downward.
            self.target_y += STEP


        # Step 9: Check whether the target is
        # below the player.
        elif self.target_y > self.player_y:

            # Step 10: Move the target upward.
            self.target_y -= STEP


        # Step 11: Update the target's position
        # on the canvas.
        self.canvas.coords(

            # Specify the target object.
            self.target,

            # Set the new left X-coordinate.
            self.target_x,

            # Set the new top Y-coordinate.
            self.target_y,

            # Set the new right X-coordinate.
            self.target_x + 25,

            # Set the new bottom Y-coordinate.
            self.target_y + 25
        )


        # Step 12: Check whether the player
        # has caught the target.
        self.check_collision()


        # Step 13: Call this function again
        # after 150 milliseconds.
        self.root.after(

            # Wait for 150 milliseconds.
            150,

            # Call the AI movement function again.
            self.ai_move
        )


    # -----------------------------------
    # Check Collision
    # -----------------------------------


    # Step 1: Define a function to check
    # whether the player catches the target.
    def check_collision(self):


        # Step 2: Calculate whether the horizontal
        # distance between player and target
        # is less than 30 pixels.
        if (

            abs(
                self.player_x - self.target_x
            ) < 30

            and

            # Step 3: Calculate whether the vertical
            # distance between player and target
            # is less than 30 pixels.
            abs(
                self.player_y - self.target_y
            ) < 30
        ):


            # Step 4: Increase the score by 1.
            self.score += 1


            # Step 5: Display the updated score.
            self.info["text"] = (

                f"Target caught! Score: {self.score}"
            )


            # Step 6: Generate a new random
            # X-coordinate for the target.
            self.target_x = random.randint(

                # Set the minimum X-coordinate.
                50,

                # Set the maximum X-coordinate.
                WIDTH - 50
            )


            # Step 7: Generate a new random
            # Y-coordinate for the target.
            self.target_y = random.randint(

                # Set the minimum Y-coordinate.
                50,

                # Set the maximum Y-coordinate.
                HEIGHT - 50
            )


# ---------------------------------------
# Main Program
# ---------------------------------------


# Step 1: Create the main Tkinter window.
root = tk.Tk()


# Step 2: Create an object of the CatchGame class.
game = CatchGame(root)


# Step 3: Start the Tkinter event loop.
# The game window remains active until closed.
root.mainloop()