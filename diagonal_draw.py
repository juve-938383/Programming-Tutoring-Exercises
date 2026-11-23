# %% ----------------------------------- FUNC2 ------------------------- #
'''
func2 (10 points)

Define func2(txt_input, width, height, png_output) with these arguments.

- txt_input is the path to a file listing the shapes to draw.
- width and height are the image dimensions in pixels.
- png_output is the path to the PNG image to create.

Create an image with a black background. Draw the shapes in txt_input in
the order they appear in the file. Where shapes overlap, the later shape
overwrites the earlier pixels.

Each line of txt_input describes one shape. Its space-separated fields
give the shape type, the three color components R G B, and the coordinates
and other parameters that define the shape.

The file can contain two types of shapes.
- Downward diagonal (direction -45°)
    diagonalDOWN R G B x y L
    The L pixels are (x,y), (x+1,y+1), ..., (x+L-1,y+L-1).
- Upward diagonal (direction +45°)
    diagonalUP R G B x y L
    The L pixels are (x,y), (x+1,y-1), ..., (x+L-1,y-(L-1)).

Each shape fits entirely within the image.

Use images.save to save the resulting image to png_output. Return the
tuple (DIAGUP, DIAGDOWN) containing the number of upward diagonals drawn
followed by the number of downward diagonals drawn.

For example, func2/in_1.txt contains the following three lines.

diagonalDOWN 0 255 0 2 3 10
diagonalUP 255 0 0 12 20 12
diagonalUP 0 0 255 5 25 8

Calling func2('func2/in_1.txt', 30, 30, 'func2/your_image_1.png')
produces an image matching 'func2/expected_1.png' and returns (2, 1).
'''

def func2(txt_input, width, height, png_output):
    black_image = [[(0,0,0) for x in range(width)] for y in range(height)]

    with open(txt_input, "r", encoding="utf-8") as f:
        rows = f.read().split("\n")

    d = {
        "diagonalUP": 0,
        "diagonalDOWN": 0
    }
    for row in rows:
        if row:
            row = row.split()
            type_diagonal, r, g, b, x, y, L = row
            r = int(r)
            g = int(g)
            b = int(b)
            x = int(x)
            y = int(y)
            L = int(L)

            x_draw = x
            y_draw = y
            color = (r, g, b)
            d[type_diagonal] += 1
            for i in range(L):
                black_image[y_draw][x_draw] = color
                if type_diagonal == "diagonalUP":
                    x_draw += 1
                    y_draw += -1
                else:  # in case of diagonalDOWN
                    x_draw += 1
                    y_draw += 1

    images.save(black_image, png_output)
    return d["diagonalUP"], d["diagonalDOWN"] 



         
    
print(func2('func2/in_1.txt', 30, 30, 'func2/out_1.png'))