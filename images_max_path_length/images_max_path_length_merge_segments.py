'''Write a function that takes the string representing a png file’s name and returns an integer as input.
The image is a black image with some white segments that join vertically and horizontally but never
intersect. The function has to return the number of pixels of the longest white segment in the image.
Examples are the images in image07.png image08.png for which the function should return the values
115 and 148, respectively.
'''

import images

def pathLength(fImageIn):
    img = images.load(fImageIn)

    # rowPoints holds all endpoints and cornerpoints by row
    # colPoints holds all endpoints and cornerpoints by column
    rowPoints = [[] for _ in range(len(img))]
    colPoints = [[] for _ in range(len(img[0]))]
    
    cornerPoints = []

    # Extract points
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

            if adj == 2 and ((adjLeft and adjRight) or (adjUp and adjDown)):
                continue

            rowPoints[y].append((x, y))
            colPoints[x].append((x, y))
            if adj == 2:
                cornerPoints.append((x, y))

    rowSegments = set()
    colSegments = set()

    # Find and store all horizontal segments
    for row in rowPoints:
        i = 0
        while i < len(row)-1:
            thisAdjRight = img[row[i][1]][row[i][0]+1] == (255, 255, 255)
            nextAdjLeft = img[row[i+1][1]][row[i+1][0]-1] == (255, 255, 255)
            if not (thisAdjRight and nextAdjLeft):
                i += 1
                continue
            connected = True
            for x in range(row[i][0], row[i+1][0]):
                if img[row[i][1]][x] != (255, 255, 255):
                    connected = False
                    break
            if connected:
                rowSegments.add(((row[i][0], row[i][1]), (row[i+1][0], row[i+1][1])))
                i += 2

    # Find and store all vertical segments
    for col in colPoints:
        i = 0
        while i < len(col)-1:
            thisAdjDown = img[col[i][1]+1][col[i][0]] == (255, 255, 255)
            nextAdjUp = img[col[i+1][1]-1][col[i+1][0]] == (255, 255, 255)
            if not (thisAdjDown and nextAdjUp):
                i += 1
                continue
            connected = True
            for y in range(col[i][1], col[i+1][1]):
                if img[y][col[i][0]] != (255, 255, 255):
                    connected = False
                    break
            if connected:
                colSegments.add(((col[i][0], col[i][1]), (col[i+1][0], col[i+1][1])))
                i += 2
    
    # Lines will be a list holding all lines, which will be
    # sets of segments. Segments are tuples of points.
    lines = []
    for p in cornerPoints:
        newLine = []
        for seg in rowSegments:
            if p in seg:
                newLine.append(seg)
                break
        for seg in colSegments:
            if p in seg:
                newLine.append(seg)
                break
        # Add newLine to lines, either by extending an existing line or creating a new one.
        present = False
        for i in range(len(lines)):
            for s in lines[i]:
                if p in s:
                    lines[i].extend(newLine)
                    present = True
                    break
            if present:
                break
        if not present:
            lines.append(newLine)

    # Remove duplicate segments
    for i in range(len(lines)):
        lines[i] = set(lines[i])

    # Compute longest segment
    maxLength = 0
    for segment in lines:
        segmentLength = 1
        for edge in segment:
            pointA = edge[0]
            pointB = edge[1]
            if pointA[0] == pointB[0]:
                segmentLength += abs(pointA[1]-pointB[1])
            else:
                segmentLength += abs(pointA[0]-pointB[0])
        maxLength = max(maxLength, segmentLength)

    return maxLength

            



print(pathLength("sample_images/image07.png"))