import random
import sys
import time
from random import randrange
import os
import turtle
import pygame
from pygame.locals import *

"""
mini game ideas
- brick breaker
- tetris
- snake 
- pac man
- pong 
- cookie clicker  ✓
- mini castle
- ball bouncer
"""

def tetris():
	pass

# pac man variables
size = width, height = (800,800)

def pac_man():
	pygame.init()
	running = True
	screen = pygame.display.set_mode((size))
	pygame.display.set_caption("Pac Man")
	screen.fill((60,60,60))

	pygame.draw.circle(
		screen,
		color:(255,0,255),
	)
	pass


clicks = 0
def cookie_clicker():
	# cookie clicker inspired by tokyoedtech via youtube
	# setup window
	wn = turtle.Screen()
	wn.title("Cookie Clicker")
	wn.bgcolor("black")
	# create new shape for cookie gif
	wn.register_shape("cookie.gif")
	# setup cookie file
	cookie = turtle.Turtle()
	cookie.shape("cookie.gif")
	cookie.speed(0)
	# draw score on screen
	pen = turtle.Turtle()
	pen.hideturtle()
	pen.color("white")
	pen.penup()
	pen.goto(0, 225)
	pen.write(f"clicks: {clicks}",
	          align="center",
	          font=("Courier New", 32, "normal"))
	# click counter function
	def clicked(x, y):
		global clicks
		clicks += 1
		pen.clear()
		pen.write(f"clicks: {clicks}",
		          align="center",
		          font=("Courier New", 32, "normal"))
	cookie.onclick(clicked)
	wn.mainloop()


# mini castle
"""
scoring
- collect all inventory items
- defeat dragon
- defeat skeleton
- rescue princess
locations
- stone gate (sword)(skeleton)
- courtyard (shield)(dragon)
- garden (rose)(key)
- tower (princess)
characters
- knight(actions)
- skeleton(attack)(defend)
- dragon(attack)(defend)
- princess(propose)
items
- sword
- shield
- key
- rose
actions
- pickup
- attack
- defend
- interact
directions
- north
- south
- east
- west
- up 
- down
map
[tower: south, up, down]
[garden: east]
[courtyard: south, west, north]
[gate: north]
"""

def mini_castle():
	class player:
		def __init__(self, name, health, inventory, equipped, description):
			self.name = name
			self.health = health
			self.inventory = inventory
			self.equipped = equipped
			self.description = description		
		def attack(self):
			pass
		def defend(self):
			pass
		def interact(self):
			pass
		def pickup(self):
			pass
		def move(self):
			pass

	class location:
		def __init__(self, name, description, directions):
			self.name = name
			self.description = description
			self, directions = directions


#cookie_clicker()
cookie_clicker()