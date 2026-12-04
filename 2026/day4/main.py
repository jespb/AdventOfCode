

from collections import defaultdict


files = ["input1.txt", "input2.txt"]


def valid(string, pattern):
    all_ = "roygbv"
    pattern = list(pattern)
    for i in range(len(pattern)):
        if pattern[i] == "?":
            pattern[i] = list(all_)

    for i in range(len(string)):
        pi = i%len(pattern)
        if string[i]!="?" and not string[i] in pattern[pi]:
            return False
        if string[i]!="?":
            pattern[pi] = string[i]

    return True

def main(filename):
    lines = [l.strip() for l in open(filename)]

    lines.append( "".join(lines) ) # Part 2


    s = []
    for line in lines:
        found = False
        i = 1
        while not found:
            if valid(line, line[:i]):
                found = True
            else:
                i+=1
        s.append(i)

    print("PART #1:", sum(s[:-1]))
    print("PART #2:", s[-1])





for f in files:
    main(f)