


files = ["input1.txt", "input2.txt"]


def main(filename):

    print("Part #1:") # I feel like this is cheating
    f = open(filename).readlines()
    acc = 2026
    for line_i in range(len(f)):
        f[line_i] = f[line_i].strip()
        if "if" in f[line_i]:
            f[line_i] += " else acc"
        acc = eval(f[line_i].split(" = ")[1])
    print(acc)


    print("Part #2:")
    import numpy as np
    current= np.array([2026])
    i = 0
    for line in f[::-1]:
        print(i, len(current))
        i+=1
        line = line.split(" ")

        if "if" in line:
            gt = line[-4]==">"
            threshold = int(line[-3])
            if line[2]=="acc" :
                if line[3] == "+":
                    v = int(line[4])
                    if gt:
                        current = np.concatenate([
                            current[current > threshold + v] - v,
                            current[current <= threshold]
                        ])
                    else:
                        current = np.concatenate([
                            current[current < threshold + v] - v,
                            current[current >= threshold]
                        ])

                if line[3] == "-":
                    v = int(line[4])
                    if gt:
                        current = np.concatenate([
                            current[current > threshold + v] + v,
                            current[current <= threshold]
                        ])
                    else:
                        current = np.concatenate([
                            current[current < threshold + v] + v,
                            current[current >= threshold]
                        ])
            else:
                if line[3] == "+":
                    v = int(line[2])
                    if gt:
                        current = np.concatenate([
                            current[current > threshold + v] - v,
                            current[current <= threshold]
                        ])
                    else:
                        current = np.concatenate([
                            current[current < threshold + v] - v,
                            current[current >= threshold]
                        ])
                if line[3] == "-":
                    v = int(line[2])
                    if gt:
                        current = np.concatenate([
                            v - current[current < v - threshold],
                            current[current <= threshold]
                        ])
                    else:
                        current = np.concatenate([
                            v - current[current > v - threshold],
                            current[current >= threshold]
                        ])

            #final_ = []
            #for c in current:
            #    acc = c
            #    for line in f[-i:]:
            #        acc = eval(line.split(" = ")[1])
            #    if acc == 2026:
            #        final_.append(c)
            #current = np.array(final_)

        else:    
            if line[2]=="acc":
                if line[3] == "+":
                    v = int(line[4])
                    current = current-v
                if line[3] == "-":
                    v = int(line[4])
                    current = current+v
            else:
                if line[3] == "+":
                    v = int(line[2])
                    current = current-v
                if line[3] == "-":
                    v = int(line[2])
                    current = v-current




    current.sort()
    final_ = []
    for c in current:
        acc = c
        for line in f:
            acc = eval(line.split(" = ")[1])
        if acc == 2026:
            final_.append(c)
    print(len(final_))
    print()



    



for f in files[:]:
    main(f)