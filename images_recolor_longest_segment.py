""" func3 (6 points)

Define func3(imagefile, output_imagefile, color). The first two arguments
are strings giving the paths to the input and output PNG files. The third,
color, is an (R, G, B) tuple.

The input image contains only white horizontal segments on a black
background. Each row has at most one white segment. Every segment starts
at the left edge of the image (column 0), and its length is the number
of white pixels it contains. There is exactly one longest segment.

Create a new image with the same segments as the input image and recolor
the longest segment using color. Save the new image as a PNG at
output_imagefile and return the length of the longest segment.
"""
import images

def func3(imagefile, output_imagefile, color):
    img = images.load(imagefile)
    longestRow = 0
    longestLength = 0
    for y in range(len(img)):
        currentLength = 0
        for x in range(len(img[0])):
            if img[y][x] == (0,0,0):
                if currentLength > longestLength:
                    longestLength = currentLength
                    longestRow = y
            else:
                currentLength += 1

    for x in range(len(img[0])):
        if img[longestRow][x] != (0,0,0):
            img[longestRow][x] = color

    images.save(img, output_imagefile)
    return longestLength