

files = ["input1.txt", "input2.txt"]

#version 1
def run(ops, v=0):
    for op in ops:
        if "*" in op:
            t = v * int(op[1:])
            if t < 10000:
                v = t
        elif "/" in op:
            v = int(v/int(op[1:]) )
        elif "bksp" in op:
            v = int(v/10)
        elif "->" in op:
            v = int(str(v).replace(op[0], op[-1]))
        elif "oct" in op:
            t = 0
            i = 0
            while v != 0:
                t += v%8* (10**i)
                v = int(v/8)
                i += 1
            if t < 10000:
                v = t
        else:
            t = v*10 + int(op)
            if t < 10000:
                v = t
    return v
          
#version 1
def gen(n, ops):
    if n == 1:
        for i in ops:
            yield [i] 
    else:
        for i in ops:
            for j in gen(n-1, ops):
                yield [i] + j





def main(filename):
    line = open(filename).readline().strip()
    line = line.replace("[","")
    line = line.replace("]","")
    line = line.split(" ")
    #line.append("nothing")

    print("PART #1")
    n_presses = 3
    d = {}
    for n in range(1,n_presses+1):
        for t in gen(n, line):
            t = t[::-1]
            d[run(t)] = str(t)
    s = 0
    for key in d.keys():
        s += int(key)
    print(s)


    print("PART #2")
    numbers_found = [0]
    ops = list(gen(1, line))
    cl = 0
    while cl != len(numbers_found):
        new = []
        for n in numbers_found:
            for op in ops:
                new.append(run(op, v=n))
        cl = len(numbers_found)
        numbers_found.extend(new)
        numbers_found = list(set(numbers_found))

    s = sum(numbers_found)
    print(s)




for f in files:
    main(f)