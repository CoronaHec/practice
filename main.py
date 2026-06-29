import pygame
import random
import time
from button import Button

pygame.init()
clock = pygame.time.Clock()

# Constants
SCREEN_WIDTH = 500
SCREEN_HEIGHT = 500

SCREEN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

GREEN_ON = (0, 255, 0)
GREEN_OFF = (0,227, 0)
RED_ON = (255, 0, 0)
RED_OFF = (227, 0, 0)
BLUE_ON = (0, 0, 255)
BLUE_OFF = (0, 0, 227)
YELLOW_ON = (255, 255, 0)
YELLOW_OFF = (227, 227, 0)

# Pass in respective sounds for each color
GREEN_SOUND = pygame.mixer.Sound("bell1.mp3") # bell1
RED_SOUND = pygame.mixer.Sound("") # bell2
BLUE_SOUND = pygame.mixer.Sound("") # bell3
YELLOW_SOUND = pygame.mixer.Sound("") # bell4

# Button Sprite Objects
green = Button(GREEN_ON, GREEN_OFF, GREEN_SOUND, 10, 10)
# each color may need a different position (260, 10), (260, 260), (260, 10)
red = 
blue = 
yellow = 

# Variables
colors = ["green", "red", "blue", "yellow"]
cpu_sequence = [] # empty list
choice = ""

"""
Draws game board
"""
def draw_board()
    # Call the draw method on all four button objects


"""
Chooses a random color and appends to cpu_sequence.
Illuminates randomly choose color
"""
def cpu_turn():
    choice = random.choice(colors) # pick random color
    cpu_sequence.append(choice) # updatre cpu sequence
    if choice == "green":
        green.update(SCREEN)
    #Check other three color options

"""
Plays pattern sequence that is being tracked by spu_sequence
"""
def repeat_cpu_sequence():
    if(len(cpu_sequence) != 0):
        for color in cpu_sequence:
            if color == "green":
                green.update(SCREEN)
            elif color == "red":
                red.update(SCREEN)
            elif color == "blue":
                blue.update(SCREEN)
            else:
                yellow.update(SCREEN)
            pygame.time.wait(500)

"""
 After cpu sequence is repeated the player must attempt to copy the same
 patter sequence. The player is given 3 seconds to select a color and 
 checks if the selected coilor matches the cpu. If player is unable to 
 select a color within 3 seconds then the game is over and the pygame 
 window closes
"""
def player_turn():
    turn_time = time.time()
    players_sequence = []
    while time.time() <= turn_time + 3 and len(players_sequence) < len(cpu_sequence):
        for event in pygame.event.get():
            if event.type == pygame.MOUSEBUTTONUP and event.button == 1: # Button click occured
                # Grab the current postition of mouse here
                if green.selected(pos): # Green button was selected
                    green.update(SCREEN) # Illuminate button
                    players_sequence.append("green") # Add player to sequence
                    check_sequence(players_sequence) # Check if player choice was correct
                    turn_time = time.time() #reset timer
                
                # Check other three options


    # If player does not select a button within 3 seconds then the game closes
    if not time.time() <= turn_time + 3:
        game_over()

"""
Check if player's move matches the cpu pattern sequence
"""
def check_sequence(players_sequence):
    if players_sequence != cpu_sequence[:len(players_sequence)]:
        game_over()

"""
quits game and closes pygame window
"""
def game_over():
    pygame.quit()
    quit()

# Game Loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.display.quit()
            pygame.quit()
            quit()
    pygame.display.update()

    draw_board() # draws button onto pygame screen
    repeat_cpu_sequence() # repeats cpu sequence if it's not empty
    cpu_turn() # cpu randomly chooses a new color
    player_turn() # player tries to recreate the cpu sequence
    pygame.time.wait(1000) # waits one second before repeating cpu sequence

    clock.tick(60)