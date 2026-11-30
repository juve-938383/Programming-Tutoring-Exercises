'''
func1 (8 points)

Define func1(png_input), where png_input is the path to a PNG image.
The image contains stars on a black background. Each star is a 3-by-3
X shape made of five pixels, one at each corner and one in the center.
In the example below, x marks a colored pixel and . marks the black
background.
x.x
.x.
x.x

Regardless of color, stars never overlap or touch at an edge or corner.

Count the stars of each color. Return a dictionary whose keys are the
star colors in the image and whose values are the corresponding counts.

For 'func1/in_1.png', the function returns
{(217, 159, 157): 3, (166, 93, 67): 2}

'''

import images

def func1(png_input):
    img = images.load(png_input)
    d = {}
    for y in range(1, len(img)-1):
        for x in range(1, len(img[0])-1):
            if img[y][x] == (0,0,0):
                continue
            color = img[y][x]
            if img[y-1][x-1] == color and img[y-1][x+1] == color and img[y+1][x-1] == color and img[y+1][x+1] == color:
                if color not in d:
                    d[color] = 0
                d[color] += 1
    return d