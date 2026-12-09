

files = ["input1.txt", "input2.txt", "input3.txt"]


def cost(mapa):
    total = 0
    costs = {"|":2, "-":3, "F":5, "7":7, "L":11, "J":13}
    for y in range(len(mapa)):
        for x in range(len(mapa[0])):
            c = mapa[y][x]
            if c in "|-F7LJ":
                total += (y + x*1000 +1) * costs[c]
    return total

def populate(mapa):
    pieces = {
        "1100":"|",
        "0011":"-",
        "0101":"F",
        "0110":"7",
        "1001":"L",
        "1010":"J",
    }

    cost_ = cost(mapa)
    cost_change = True

    while cost_change:
        for y in range(len(mapa)):
            for x in range(len(mapa[0])):
                c = mapa[y][x]
                if c == ".":
                    empty = [
                        1 if y>0 and mapa[y-1][x]=="." else 0,
                        1 if y<len(mapa)-1 and mapa[y+1][x]=="." else 0,
                        1 if x>0 and mapa[y][x-1]=="." else 0,
                        1 if x<len(mapa[0])-1 and mapa[y][x+1]=="." else 0,
                    ]
                    forced = [
                        1 if y>0 and mapa[y-1][x] in "|F7" else 0,
                        1 if y<len(mapa)-1 and mapa[y+1][x] in "|JL" else 0,
                        1 if x>0 and mapa[y][x-1] in "-FL" else 0,
                        1 if x<len(mapa[0])-1 and mapa[y][x+1] in "-J7" else 0,
                    ]
                    sol = [0,0,0,0]
                    if sum(forced) ==2:
                        sol = forced
                    elif sum(forced) ==0 and sum(empty)==2:
                        sol = empty
                    elif sum(forced) == 1 and sum(empty)==1:
                        sol = [ max(forced[z], empty[z]) for z in range(4)]


                    f_ = "".join([str(z) for z in sol])
                    if f_ in pieces.keys():
                        mapa[y][x] = pieces[f_]


        new_cost = cost(mapa)
        cost_change = new_cost != cost_
        cost_ = new_cost

    return mapa


def main(filename):
    print(filename)
    f = open(filename)

    mapa = [list(line.strip()) for line in f]

    [print(l) for l in mapa]
    print()

    mapa = populate(mapa)

    [print(l) for l in mapa]
    print()

    print("Cost:", cost(mapa))

    print()



for f in files[:2]:
    main(f)