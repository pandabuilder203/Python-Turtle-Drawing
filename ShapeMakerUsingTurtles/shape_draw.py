import turtle
import random, os, sys, time
from random import randrange
import tkinter as tk
from tkinter import ttk


"""
GUI
Shape Selector
- Trigon (triangle): 3 sides
- Tetragon (square): 4 sides
- Pentagon: 5 sides
- Hexagon: 6 sides
- Heptagon: 7 sides
- Octagons: 8 sides
- Nonagon: 9 sides
- Decagon: 10 sides
- Undecagon: 11 sides
- Dodecagons: 12 sides
- spiral
- circle
Color Selector
- random colors
- dropdown menu with 15 color options
- shape fill color select
Start Button
"""


root = tk.Tk()
root.resizable(10, 10)
#root.geometry("480x320")
root.rowconfigure((0, 1, 2, 3), weight=1)
root.columnconfigure((0, 1, 2), weight=1)
# screen size
s_w = root.winfo_screenwidth()
s_h = root.winfo_screenheight()
print("screen width "+str(s_w))
print("screen height "+str(s_h))

shapes = ['Triangle', 'Sprial', 'Circle', 'Polygon']
colors = ['White', 'Black', 'Pink', 'Red', 'Yellow', 'Green']


# shape picker
def val_sel(event):
	print('Test pink')
	if shape_sel.get() == 'Polygon':
		side_num.grid(row=2, column=1)
	else:
		side_num.grid_remove()
	pass

# select shape
shape_sel = tk.StringVar()
shape_menu = ttk.Combobox(
 root,
 textvariable=shape_sel,
 values=list(shapes),
)
shape_menu.grid(row=0, column=1)
shape_menu.current()
shape_menu.bind('<<ComboboxSelected>>', val_sel)
# shape label
shape_lbl = tk.Label(text='Shape: ')
shape_lbl.grid(row=0, column=0)

# color select
# specify type of conversion
color_sel = tk.StringVar()
color_menu = ttk.Combobox(
 root,
 textvariable=color_sel,
 values=list(colors),
)
color_menu.grid(row=1, column=1)
color_menu.current()
color_menu.bind('<<ComboboxSelected>>', val_sel)

# color label
color_lbl = tk.Label(text='Color: ')
color_lbl.grid(row=1, column=0)

# polygon side selector
side_num = ttk.Spinbox(root, 
				   from_=4,
				   to=12,
					   justify='center')
side_num.grid_remove()
side_num.set(4)

# start drawing btn
draw_btn = tk.Button(text="Start Drawing", command = lambda: draw_hex())
draw_btn.grid(row=4, column=0, columnspan=3)

# shape drawing 
def draw_hex():
	# create window 
	s = turtle.Screen()
	s.title("Shapes Background")
	s.bgcolor()
	s.listen()
	
	# start position
	x = s_w/2
	y = s_h/2

	# forward movement range
	fmr = s_w/10
	
	# forward movement
	fm = fmr

	# number of sides list
	nsl = range(2, 12)

	# number of sides
	ns = random.choice(nsl)

	# turn angle
	ta = 180

	# setting shape angles
	if ns == ns:
		ta = ta / (ns / 2)

	# turn angle radius
	tar = ta

	# color list
	cl = [
	 "yellow", "gold", "orange", "red", "maroon", "violet", "magenta", "purple",
	 "navy", "blue", "skyblue", "cyan", "turquoise", "lightgreen", "green",
	 "darkgreen", "chocolate", "brown", "black", "gray", "white"
	]

	# main window
	s = turtle.Screen()
	pc = random.choice(cl)
	s.bgcolor(pc)
	s.screensize(canvwidth=s_w, canvheight=s_h)

	# marker tool
	t = turtle.Turtle()
	t.pen(pencolor=random.choice(cl), fillcolor="blue", pensize=5, speed=10)
	t.penup()
	t.goto(x, y)
	t.pendown()
	t.shape('turtle')
	tile_col = 0
	tile_row = 0

	for i in range(10000):
		for i in range(ns):
			t.fd(fm)
			t.lt(tar)

		# start next shape
		y += (1.732051 * fm)
		t.penup()
		t.goto(x, y)
		t.pendown()
		tile_col += 1

		# start next row
		if y >= s_h:
			x += (fm * 1.5)
			y -= (s_h*2)
#			y -= (1.732051 * fm) * 5.5
			tile_row += 1

		# start redrawing with new color
		if x >= s_w:
			t.pen(pencolor=random.choice(cl), fillcolor="blue", pensize=5, speed=10)
			x = s_w-(s_w*2)
			y -= 346.4102 * 5.5
			# main window color change
			pc = random.choice(cl)
			s.bgcolor(pc)
		print("tile row: "+str(tile_row)+"\r")
		print("turn angle radius: "+str(tar)+"\r")
		print("number of sides: "+str(ns)+"\r")
		print("color: "+str(pc)+"\r")
		print("iteration: "+str(i)+"\r")



"""
To Do 
- Add stop drawing keyboard shortcut
- 

"""
