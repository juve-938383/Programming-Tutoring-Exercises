'''Write a function that takes the string representing a png file’s name and returns an integer as input.
The image is a black image with some white segments that join vertically and horizontally but never
intersect. The function has to return the number of pixels of the longest white segment in the image.
Examples are the images in image07.png image08.png for which the function should return the values
115 and 148, respectively.
'''


# Starting from a pixel and given an initial direction, follows the path until the end of the segment and returns the length in pixels.
def followPath(img, x, y, direction, checkedCorners):
    currentY = y + direction[0]
    currentX = x + direction[1]
    length = 0
    while currentX >= 0 and currentX < len(img[0]) and currentY >= 0 and currentY < len(img):
        if img[currentY][currentX] == (0,0,0):
            break
        adj = 0       
        adj += 0 if currentY == 0 else 1 if img[currentY-1][currentX] == (255, 255, 255) else 0
        adj += 0 if currentY == len(img)-1 else 1 if img[currentY+1][currentX] == (255, 255, 255) else 0
        adj += 0 if currentX == 0 else 1 if img[currentY][currentX-1] == (255, 255, 255) else 0
        adj += 0 if currentX == len(img[0])-1 else 1 if img[currentY][currentX+1] == (255, 255, 255) else 0

        adjLeft = False if currentX == 0 else img[currentY][currentX-1] == (255, 255, 255)
        adjRight = False if currentX == len(img[0])-1 else img[currentY][currentX+1] == (255, 255, 255)
        adjUp = False if currentY == 0 else img[currentY-1][currentX] == (255, 255, 255)
        adjDown = False if currentY == len(img)-1 else img[currentY+1][currentX] == (255, 255, 255)

        # Path pixel
        length += 1
        if adj!=2 or (adjLeft and adjRight) or (adjUp and adjDown):
            currentY += direction[0]
            currentX += direction[1]
            continue

        # Corner pixel, update the direction
        checkedCorners.add((currentX,currentY))
        if direction[0] == 0:
            if img[currentY-1][currentX] == (255, 255, 255):
                direction = (-1, 0)
            elif img[currentY+1][currentX] == (255, 255, 255):
                direction = (1, 0)
        elif direction[1] == 0:
            if img[currentY][currentX-1] == (255, 255, 255):
                direction = (0, -1)
            elif img[currentY][currentX+1] == (255, 255, 255):
                direction = (0, 1)
        currentY += direction[0]
        currentX += direction[1]

    return length


# Starting from a corner pixel, follows the path on both directions starting from it until it counts all pixels belonging to this segment
def segmentLength(img, x, y, checkedCorners):

    adjLeft = False if x == 0 else img[y][x-1] == (255, 255, 255)
    adjRight = False if x == len(img[0])-1 else img[y][x+1] == (255, 255, 255)
    adjUp = False if y == 0 else img[y-1][x] == (255, 255, 255)
    adjDown = False if y == len(img)-1 else img[y+1][x] == (255, 255, 255)
    
    dirs = {(0, -1): adjLeft, (0, 1): adjRight, (-1, 0): adjUp, (1, 0): adjDown}
    checkedFirst = False
    for d in dirs.items():
        if d[1]:
            if checkedFirst:
                secondDirection = d[0]
            else:
                firstDirection = d[0]
                checkedFirst = True
   
    firstLength = followPath(img, x, y, firstDirection, checkedCorners)
    secondLength = followPath(img, x, y, secondDirection, checkedCorners)

    return firstLength + secondLength + 1



def pathLength(fImageIn):
    img = images.load(fImageIn)

    # To store all already visited corners
    checkedCorners = set()

    longestStrip = 0
    for y in range(len(img)):
        for x in range(len(img[0])):
            if img[y][x] == (0,0,0):
                continue
 
            adj = 0
            adj += 0 if y == 0 else 1 if img[y-1][x] == (255, 255, 255) else 0
            adj += 0 if y == len(img)-1 else 1 if img[y+1][x] == (255, 255, 255) else 0
            adj += 0 if x == 0 else 1 if img[y][x-1] == (255, 255, 255) else 0
            adj += 0 if x == len(img[0])-1 else 1 if img[y][x+1] == (255, 255, 255) else 0

            adjLeft = False if x == 0 else img[y][x-1] == (255, 255, 255)
            adjRight = False if x == len(img[0])-1 else img[y][x+1] == (255, 255, 255)
            adjUp = False if y == 0 else img[y-1][x] == (255, 255, 255)
            adjDown = False if y == len(img)-1 else img[y+1][x] == (255, 255, 255)

            # Skip if it's not a corner
            if adj!=2 or (adjLeft and adjRight) or (adjUp and adjDown):
                continue
            # Skip if this corner has been visited
            if (x, y) in checkedCorners:
                continue

            checkedCorners.add((x, y))
            c = segmentLength(img, x, y, checkedCorners)

            longestStrip = max(longestStrip, c)

    return longestStrip

print(pathLength("sample_images/image07.png"))