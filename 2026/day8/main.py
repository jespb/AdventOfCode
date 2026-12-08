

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

def main(filename):
    f = open(filename)

    seed = f.readline().strip().split(" ")[-1]
    start = int(f.readline().strip().split(" ")[-1])
    length = int(f.readline().strip().split(" ")[-1])

    target_len = start+length

    pw = step(seed, target_len)[start-1:start+length-1]

    print(pw)


    #start += 100000000000000
    #start += 0
    #seed = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"[:len(seed)]
    #target_len = start+length

    #pw = step(seed, target_len)

    #for i in range(start, start+length):
    #    ind = i
    #    while ind >= len(seed):
    #        g = whichGroup(ind)
    #        gfirst = firstElem(g)
    #        ind_g = ind - gfirst
    #        len_g = g+1

    #        k = ind - len(seed)
    #        ind = k
    #    print(pw[ind])
            





    print(pw)








for f in files[:1]:
    main(f)