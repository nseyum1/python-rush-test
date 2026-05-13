
# Assignment 1: draw a rectangle made of o, -, and |
# example for rush(5, 3):
# o---o
# |   |
# o---o


import sys   # we need sys so we can print errors to stderr
def rush(x, y):
    # x is the width (how many columns), y is the height (how many rows)
 
    # first, make sure the size is okay
    # if width or height is zero or negative, that's a problem

    """
    Display a rectangle of width x and height y using:
        o  for the four corners
        -  for the top and bottom edges
        |  for the left and right edges
        ' ' for the interior
    """
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return  # stop here, nothing else to draw

    for i in range(y):   # now we loop through every row (top to bottom).
        line = ""    # start with an empty line, we will build it character by character.
        for j in range(x):    # loop through every column in this row (left to right).
            # figure out where we are on the rectangle
            is_top = (i == 0) # are we on the top row?.
            is_bottom = (i == y - 1)  # are we on the bottom row?
            is_left = (j == 0) # are we on the left side?
            is_right = (j == x - 1)  # are we on the right side?
         # the four corners get an "o"
            if (is_top or is_bottom) and (is_left or is_right):
                line += "o"
                # the top and bottom rows (not corners) get a "-".
            elif is_top or is_bottom:
                line += "-"
                 # the left and right sides (not corners) get a "|".
            elif is_left or is_right:
                line += "|"
                 # everything else is the inside, so just a space.
            else:
                line += " "
        print(line)
# print the finished line

# this part only runs when you call the file directly, like:
#   python3 rush.py 5 3
# the testers will use their own main.py, so this is just for me to test.
if __name__ == "__main__":
    if len(sys.argv) == 3:
        try:
            rush(int(sys.argv[1]), int(sys.argv[2]))
        except ValueError:
            print("Invalid size", file=sys.stderr)
    else:
        rush(5, 5)
# default test size