

from collections import defaultdict


files = ["input1.txt", "input3.txt","input2.txt"]


def main(filename):
    f = open(filename)

    maps = []
    tmp = []
    for line in f:
        line = line.strip()
        if line == "":
            maps.append(tmp)
            tmp = []
        else:
            tmp.append(line)


    # PART 1
    print("PART 1")
    for m in maps:
        sq = 0
        for y in range(len(m)):
            for x in range(len(m[0])):
                if m[y][x] == "#":
                    for yi in range(y+1, len(m)):
                        if m[yi][x] == "#" and x+yi-y < len(m[0]):
                            if m[y][x+yi-y] == "#" and m[yi][x+yi-y] == "#":
                                sq += 1
        print(sq)


    # PART 2
    print("PART 2")
    for m in maps:
        sq = 0
        for y in range(len(m)):
            for x in range(len(m[0])):
                if m[y][x] == "#":

                    for yi in range(y):
                        for xi in range(x+1):
                            if m[yi][xi] == "#":

                                y_off = y-yi
                                x_off = x-xi

                                yii1 = y+x_off
                                xii1 = x-y_off

                                yii2 = yi+x_off
                                xii2 = xi-y_off

                                if yii1<len(m) and yii2<len(m) and xii2>=0 and xii1>=0:
                                    if m[yii1][xii1] == "#" and m[yii2][xii2] == "#":
                                        #print(y,x,yi,xi,yii1,xii1,yii2,xii2)
                                        sq += 1
        print(sq)



for f in files[:]:
    main(f)