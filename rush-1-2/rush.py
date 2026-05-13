# Assignment 2: draw a rectangle made of /, \, and *
# example for rush(5, 3):
# /***\
# *   *
# \***/

import sys # we need sys so we can print errors to stderr.
def rush(x, y):
    # x is the width (columns), y is the height (rows)
    # check the size first.
    """
    Display a rectangle of width x and height y using:
        /  top-left and bottom-right corners
        \\  top-right and bottom-left corners
        *  for all edges
        ' ' for the interior
    When x == 1 or y == 1 the corners collapse and only '*' is used.
    """
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return
    # special case: if either the width or height is 1, there are no real corners.
    # in that case, every edge character is just "*".
    # we only draw the slash corners when we have a real rectangle (both x and y > 1).

    has_corners = (x > 1 and y > 1)
 # loop through every row
    for i in range(y):
        line = ""
        # loop through every column in this row.
        for j in range(x):
            is_top = (i == 0) 
            is_bottom = (i == y - 1) 
            is_left = (j == 0)
            is_right = (j == x - 1)

            if has_corners and is_top and is_left: # top-left corner is "/"
                line += "/"
            elif has_corners and is_top and is_right: # top-right corner is "\".
                line += "\\"
            elif has_corners and is_bottom and is_left:   # bottom-left corner is "\".
                line += "\\"
            elif has_corners and is_bottom and is_right: # bottom-right corner is "/".
                line += "/"
            elif is_top or is_bottom or is_left or is_right:  # any other edge (top, bottom, left, right) is "*"
                line += "*"
            else:     # inside the rectangle is just empty space
                line += " "
        print(line)

# only runs when I call the file directly with python3 rush.py 5 3
if __name__ == "__main__":
    if len(sys.argv) == 3:
        try:
            rush(int(sys.argv[1]), int(sys.argv[2]))
        except ValueError:
            print("Invalid size", file=sys.stderr)
    else:
        rush(5, 5)
