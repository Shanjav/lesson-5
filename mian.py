# this is when you import ramdon and pgzun(so just tutle).
from random import randint
import pgzrun

# this makes sure how big the playing screen is.
WIDTH=400
HEIGHT=400
TITLE="Hit the bee!!!"

# Bacically just charactors
bee=Actor("bee")
bee.pos=100,100

flower=Actor("flower")
flower.pos=200,200

# Shows the begining of the score and if the game is finished(which it hasn't finished).
score = 0
GAME_OVER = False

# if we need to write or place something, we have to make a draw funtion and put it in the draw function.
def draw():
    screen.blit("grass",(0,0))
    bee.draw()
    flower.draw()
    screen.draw.text("score :" +str(score), color="black", topleft=(10,10))
    if GAME_OVER:
        screen.fill("Blue")
        screen.draw.text("Times up!! Your score is :" +str(score), color="black",midtop=(WIDTH/2,10))

# Tells the code where to put the flower.
def move_flower():
    flower.x = randint(50,350)
    flower.y = randint(50,350)

# This allows the bee to move by the keyboard.
def update():
    global score
    if keyboard.right:
        bee.x = bee.x+2
    elif keyboard.left:
        bee.x = bee.x-2
    elif keyboard.up:
        bee.y = bee.y-2
    elif keyboard.down:
        bee.y = bee.y+2
    if bee.colliderect(flower):
        score = score+10
        move_flower()

#this makes the game over(so basically just a load off screen)
def time_up():
    global GAME_OVER
    GAME_OVER = True
    
# this put a limt for the game(in this one it's 1 min)
clock.schedule(time_up,60.0)

# you need this so the actual game can work
pgzrun.go()

