

from collections import defaultdict


files = ["input1.txt", "input2.txt"]


def solve(mapa):
    explored = []
    to_explore = [(0,1,1)]
    found = False
    while not found:
        cost, y, x = to_explore.pop(0)
        explored.append( (y,x) )

        if mapa[y][x] == "S":
            return cost

        if not (y-1,x) in explored and mapa[y-1][x] in ".S":
            to_explore.append( (cost+1, y-1, x) )
        if not (y+1,x) in explored and mapa[y+1][x] in ".S":
            to_explore.append( (cost+1, y+1, x) )
        if not (y,x-1) in explored and mapa[y][x-1] in ".S":
            to_explore.append( (cost+1, y, x-1) )
        if not (y,x+1) in explored and mapa[y][x+1] in ".S":
            to_explore.append( (cost+1, y, x+1) )


def solve_all(mapas):
    explored = []

    init = [0]+ [1]*(len(mapas)*2)
    to_explore = [tuple(init)]
    while to_explore:
        to_explore.sort(key=lambda x: (x[0], -sum(x[1:])) )
        p = to_explore.pop(0)
        cost = p[0]

        
        pos = list(p[1:])
        explored.append( tuple(pos) )

        dirs = [pos[:],pos[:],pos[:],pos[:]]
        over = [0]*len(mapas)
        for i in range(0,len(pos),2):
            y = pos[i]
            x = pos[i+1]
            mapa = mapas[i//2]
        
            if mapa[y][x] == "S":
                over[i//2]=1
                if sum(over)==len(mapas):
                    return cost

            if mapa[y-1][x] in ".2":
                dirs[0][i]-=1
            if mapa[y+1][x] in ".S":
                dirs[1][i]+=1
            if mapa[y][x-1] in ".S":
                dirs[2][i+1]-=1
            if mapa[y][x+1] in ".S":
                dirs[3][i+1]+=1
        

        app = []
        for pos in dirs:
            t = tuple(pos)
            if not t in app:
                app.append(t)

        for pos in app:
            t = tuple([cost+1]+ list(pos) )
            if not pos in explored and not t in to_explore :
                to_explore.append( t )




def splitMap(mapa):
    splitPoints = []
    for i in range(len(mapa[0])):
        if mapa[1][i] == "@":
            splitPoints.append(i)
    splitPoints.append(len(mapa[0]))

    mapas = []
    for i in range(len(splitPoints)-1):
        tmp = []
        for line in mapa:
            tmp.append(line[splitPoints[i]-1:splitPoints[i+1]].replace("@",".") )
        mapas.append(tmp)
    return mapas

def main(filename):
    f = open(filename)

    mapas = []
    tmp = []
    for line in f:
        line = line.strip()
        if len(line)==0:
            mapas.append(tmp)
            tmp = []
        else:
            tmp.append(line)
    mapas.append(tmp)

    mult = 1
    for m in mapas:
        submaps = splitMap(m)

        sum_ = 0
        for sm in submaps:
            dist = solve(sm)
            sum_ += dist
        print(sum_)
        mult *= sum_
    
    print("PART #1:", mult)

    mult = 1
    for m in mapas:
        submaps = splitMap(m)

        dist = solve_all(submaps)
        mult *= dist
        print(dist)
    
    print("PART #2:", mult)



    



for f in files[:1]:
    main(f)