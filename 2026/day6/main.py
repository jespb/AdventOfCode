

from collections import defaultdict


files = ["input1.txt", "input2.txt"]


def main(filename):
    f = open(filename)

    elements = []
    distances = {}
    pairs = {}

    for line in f:
        line = line.strip()
        line = line.split("-")
        line[1] =line[1].split(",")
        elements.append(line[0])
        elements.extend(line[1])
        for e in line[1]:
            distances[line[0]+" "+e] = 1
            distances[e+" "+line[0]] = 1
    for e in elements:
        distances[e+" "+e]=0
    elements = sorted(list(set(elements)))
    for e1 in elements:
        pairs[e1] = []
        for e2 in elements:
            if e1+" "+e2 in distances.keys() and distances[e1+" "+e2] == 1:
                pairs[e1].append(e2)

    #print(pairs)


    for e in elements:
        to_explore = []
        for e2 in elements:
            if e+" "+e2 in distances.keys() and distances[e+" "+e2]==1:
                to_explore.append(e2)

        depth = 1
        while to_explore:
            depth += 1
            tmp = []
            for e2 in to_explore:
                for e3 in pairs[e2]:
                    if not e+" "+e3 in distances.keys(): 
                        distances[e+" "+e3] = depth
                        tmp.append(e3)
            to_explore = tmp   

                        
    min_d = 999999
    value = 999999
    for e_i in range(len(elements)):
        e = elements[e_i]
        dists = [distances[e+" "+e1] for e1 in elements]
        max_d = max(dists)
        if max_d < min_d:
            min_d = max_d
            value = e 

    print("\nPart #1:", value)


    if len(elements)==9: #example
        id1 = (11,20)
        id2 = (10,22)
        id3 = (12,20)
        target = 7
    else:
        id1 = (47,30)
        id2 = (29,59)
        id3 = (56,35)
        target =2026
    
    print("\nPART #2")
    print("Distance 1-2:", distances["1 2"])
    print("Distance 1-3:", distances["1 3"])
    print("Distance 2-3:", distances["2 3"])
    print("Distance 1-T:", distances["1 %s"%target])
    print("Distance 2-T:", distances["2 %s"%target])
    print("Distance 3-T:", distances["3 %s"%target])

    valid = []
    d1 = distances["1 %s"%target]
    for i in range(d1):
        valid.append( (id1[0]+d1-i, id1[1]+i) )
        valid.append( (id1[0]+d1-i, id1[1]-i) )
        valid.append( (id1[0]-d1+i, id1[1]+i) )
        valid.append( (id1[0]-d1+i, id1[1]-i) )
    
    d2 = distances["2 %s"%target]
    valid2 = []
    for p1, p2 in valid:
        if abs(id2[0]-p1) + abs(id2[1]-p2) == d2:
            valid2.append( (p1,p2) )

    d3 = distances["3 %s"%target]
    valid3 = []
    for p1, p2 in valid2:
        if abs(id3[0]-p1) + abs(id3[1]-p2) == d3:
            valid3.append( (p1,p2) )

    #print(valid)
    #print(valid2)
    print(valid3)


for f in files[:]:
    main(f)