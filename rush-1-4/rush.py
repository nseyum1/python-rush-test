# Assignment 4: draw a rectangle made of A, B, and C
# left corners are A (top-left and bottom-left), right corners are C
# the rest of the edge is B
# example for rush(5, 3):
# ABBBC
# B   B
# ABBBC
import sys # for printing errors to stderr
def rush(x, y):
    # x is the width, y is the height.
    # check the size first.
    """
    Display a rectangle of width x and height y using:
        A  top-left and bottom-left corners
        C  top-right and bottom-right corners
        B  for all edges
        ' ' for the interior
    When x == 1 or y == 1 the corners collapse and only 'B' is used.
    """
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return
    # no real corners if the rectangle is only 1 wide or 1 tall.

    has_corners = (x > 1 and y > 1)
 # go through each row.
    for i in range(y):
        line = ""
         # go through each column in this row
        for j in range(x):
            is_top = (i == 0)
            is_bottom = (i == y - 1)
            is_left = (j == 0)
            is_right = (j == x - 1)

            if has_corners and (is_top or is_bottom) and is_left:  # the left side corners (top left and bottom left) are A.
                line += "A"
            elif has_corners and (is_top or is_bottom) and is_right:  # the right side corners (top-right and bottom-right) are C.
                line += "C"
            elif is_top or is_bottom or is_left or is_right:  # everywhere else on the edge is B.
                line += "B"
            else:   # inside is empty
                line += " "
        print(line)

# only runs when I call the file directly with: python3 rush.py 5 3
if __name__ == "__main__":
    if len(sys.argv) == 3:
        try:
            rush(int(sys.argv[1]), int(sys.argv[2]))
        except ValueError:
            print("Invalid size", file=sys.stderr)
    else:
        rush(5, 5)
