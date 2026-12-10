

from collections import defaultdict


files = ["input1.txt", "input2.txt"]


def main(filename):
    f = open(filename)
    f = [l.strip().split(" ") for l in f]

    to_solve = []
    solved = {}

    for line in f:
        if "at" in line:
            solved[line[0]] = eval(line[-1])
        else:
            to_solve.append(line)
    i = 0
    to_solve.sort()
    while to_solve:
        if len(to_solve)<= 486 and len(to_solve)>100:
            print(len(to_solve))
            for e in to_solve:
                print(e)
            for e in sorted(solved.keys()):
                print(e, solved[e])
            assert False


        line = to_solve[i]

        if "from" in line:
            if line[-1] in solved.keys():
                tmp = eval(line[2])
                prev = solved[line[-1]]
                solved[line[0]] = prev[0]+tmp[0], prev[1]+tmp[1]
                to_solve.pop(i)

            elif line[0] in solved.keys():
                tmp = eval(line[2])
                prev = solved[line[0]]
                solved[line[-1]] = prev[0]-tmp[0], prev[1]-tmp[1]
                to_solve.pop(i)

        if "between" in line:
            if line[-1] in solved.keys() and line[-3] in solved.keys():
                tmp = solved[line[-3]]
                prev = solved[line[-1]]
                solved[line[0]] = (prev[0]+tmp[0])//2, (prev[1]+tmp[1])//2
                to_solve.pop(i)


            elif line[0] in solved.keys() and line[-3] in solved.keys():
                tmp = solved[line[0]]
                prev = solved[line[-3]]
                solved[line[-1]] = tmp[0]*2-prev[0], tmp[0]*2-prev[0]
                to_solve.pop(i)


            elif line[0] in solved.keys() and line[-1] in solved.keys():
                tmp = solved[line[0]]
                prev = solved[line[-1]]
                solved[line[-3]] = tmp[0]*2-prev[0], tmp[0]*2-prev[0]
                to_solve.pop(i)


        i = (i+1)%len(to_solve)

        if "1" in filename: #example
            if "SHOVEL" in solved.keys():
                print("SHOVEL:",solved["SHOVEL"])
                break
            if "SHOVEL" in solved.keys() and "X" in solved.keys():
                print("SHOVEL:",solved["SHOVEL"])
                print("X:     ",solved["X"])
                break





for f in files[:]:
    main(f)