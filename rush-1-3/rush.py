# Assignment 3: draw a rectangle made of A, B, and C
# top corners are A, bottom corners are C, the rest of the edge is B
# example for rush(5, 3):
# ABBBA
# B   B
# CBBBC
import sys # we need sys so we can print errors to stderr.
def rush(x, y):
    # x is the width, y is the height
    """
    Display a rectangle of width x and height y using:
        A  top-left and top-right corners
        C  bottom-left and bottom-right corners
        B  for all edges
        ' ' for the interior
    When x == 1 or y == 1 the corners collapse and only 'B' is used.
    """
     # check the size first
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return
# if it is only 1 wide or 1 tall, there are no real corners.
    # in that case everything is just B
    has_corners = (x > 1 and y > 1)
 # go row by row
    for i in range(y):
        line = ""
          # go column by column inside this row
        for j in range(x):
            is_top = (i == 0)
            is_bottom = (i == y - 1)
            is_left = (j == 0)
            is_right = (j == x - 1)

            if has_corners and is_top and (is_left or is_right):  # top corners (top-left and top-right) are A
                line += "A"
            elif has_corners and is_bottom and (is_left or is_right):  # bottom corners (bottom-left and bottom-right) are C
                line += "C"
            elif is_top or is_bottom or is_left or is_right:  # any other edge piece is B
                line += "B"
                 # inside is empty.
            else:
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
