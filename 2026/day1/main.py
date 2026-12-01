

from collections import defaultdict


files = ["input1.txt", "input2.txt"]


def main(filename):
    f = open(filename)

    d = defaultdict(int)
    for l in f:
        d[int(l.strip())] += 1

    v = []
    for k in d.keys():
        v.append([d[k], k])

    v.sort(reverse=True)
    
    print("Part #1:", v[0][1]*v[1][1]*v[2][1])
    print("Part #2:", v[-1][1]*v[-2][1]*v[-3][1])





for f in files:
    main(f)