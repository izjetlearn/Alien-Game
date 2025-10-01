# import pygame zero library
import pgzrun
from random import randint

# pygame standard for decidng the title of your game window
TITLE = "Good Shot"
# pygame standard for deciding the width and height for your game window in pixels
WIDTH = 500
HEIGHT = 500

# variable to store the messsage displayed on your screen
message = ""

# actor is built-in object in pgzero
# interacts with other actors, move around on screen
# similar to Sprite in Scratch
alien = Actor('alien')


# default function which will be called update to the screen
def draw():
    # screen is another built-in object
    screen.clear()
    screen.fill(color = (128, 0, 0))
    # place_alien()
    alien.draw()
    screen.draw.text(message, center = (400,10), fontsize= 30)

def place_alien():
    alien.x = randint(50,WIDTH-50)
    alien.y = randint(50,WIDTH-50)

def on_mouse_down(pos):
    #print("Hello world")
    global message
    if alien.collidepoint(pos):
        message = "Nice Shot"
        place_alien()
    else:
        message = "You missed"



place_alien()
pgzrun.go()