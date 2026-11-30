""" func4 (6 points)

Define func4(L, A, sfondo, file_rettangoli, imagefile_out).

- L, A and sfondo give the width, height and background color of the
  image to create.
- file_rettangoli is the path to a file that describes one rectangle per line.
- imagefile_out is the path where you must save the resulting image.

Each line of the rectangle file contains seven space-separated values in
this order: x, y, width, height, R, G, B. The coordinates x and y identify
the rectangle's top-left corner. The filled rectangle covers columns
x through x + width - 1 and rows y through y + height - 1, inclusive.
Every rectangle fits entirely within the image.

Draw the filled rectangles in the order they appear in the file and save
the image to imagefile_out. Return the sum of the pixel counts of all
rectangles. Count each rectangle's full area, including pixels overwritten
by a later rectangle.
"""
import images

def func4(L : int, A : int, sfondo : tuple[int,int,int], file_rettangoli : str, imagefile_out : str) -> int:
    with open(file_rettangoli, "r", encoding="utf-8") as f:
        string = f.readlines()
    rects =[]

    for s in string:
        s = s.split()
        rects.append([int(s[i]) for i in range(len(s))])
    
    img = [[sfondo for _ in range(L)] for _ in range(A)]
    totalArea = 0

    for r in rects:
        totalArea += r[2] * r[3]
        color = (r[4], r[5], r[6])
        for y in range(r[3]):
            for x in range(r[2]):
                img[r[1] + y][r[0] + x] = color

    images.save(img, imagefile_out)
    return totalArea