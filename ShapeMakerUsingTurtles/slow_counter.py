import timer as Timer
import random
import sys
import time

# start up screen
def print_slowly(text):
    for x in text:
        print(x, end=''),
        sys.stdout.flush()
        time.sleep(0.2)

i = range(0,1001)

for x in i:
	print_slowly(str(x)+"\r")
else:
	print("all done")
