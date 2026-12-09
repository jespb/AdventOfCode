

from collections import defaultdict


files = ["input1.txt", "input2.txt"]


def step(str1, len1, i=0):


    while len(str1) <= len1:
        sub = str1[i:i+i+1]
        str1 += sub[::-1]
        i += 1   

    return str1

def whichGroup(n):
    return int( ((8*n+1)**0.5 -1)/2 )

def firstElem(n):
    return n*(n+1)//2

def lastElem(n):
    return firstElem(n+1)-1

def main(filename):
    f = open(filename)

    seed = f.readline().strip().split(" ")[-1]
    start = int(f.readline().strip().split(" ")[-1])
    length = int(f.readline().strip().split(" ")[-1])

    target_len = start+length

    pw = step(seed, target_len)[start-1:start+length-1]

    print(pw)

    start  += 100000000000000

    ls = len(seed)
    for v in range(start-1, start+length-1):

        while v >= ls:
            g = whichGroup(v-ls)
            index_in_g = lastElem(g) - (v-ls)
            v = g + index_in_g 

        print(seed[v], end="")
    print()













for f in files[:]:
    main(f)