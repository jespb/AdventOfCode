

from collections import defaultdict

def minabove(a, v):
    for e in v:
        if e>a:
            return e
    return v[0]

def main():
    line = "roygbv"
    print(line)

    example1 = ["obbvb", "roygbv", "vbgyor", "vvvvvv"]
    example2 = ["rybryb", "vrvbvg", "groovyyoyo", "roygbvroygbvroygbv"]
    problem = "vgrgbgrrbgrobgbrvrgrbrooggrggggoggrorrgvvgrrovgvgbgbrgvbrgoroggrrrrorrrogbrogogrggbrrrovggbrrvrogvrgbboogrbbvvoorvggrbbooorbbovroobrorrgogbgggggorbogbbrbrooogbrvgvoogovvobborgvgvgovrgbvobgogrvroorbgrbgrroogorvggrogvrrvoogooggobobrrgborgvrogbgbvvrvgvoobrborrbgrbrbgvvgogoovbooororovgrrgrgbbgggroovoorrrrorvbrbrrobrggrrrbgogogggvvgrvbbrooggbbbobrroggggorovbbrgrovggogogogrbgvgbgobvrbbobgogvorvbbogorobvvovrorvororgbogorggvgborrrrrvoggoogogrvogorrggrrgbvbobgovrrbrrrbrgorbrvogovvgrgvbrbvbbbbrvoobogrbrogbgroborbrrobrgoorbrovorvobgbggbbgoborggorgorovrbobgbggogoogrborrorvrggbggobbbrbgrrggbggrrggvrbvrroovvgrrbbrrororgbbgobvogoorogvgogvgrorrogrgbrgroggovborgbrobbgogvvvbrgrrgbbrvrorrvvbrvorgbbbooroobbbooorvrgvgbggogggorgrrgrbgbbooobgbrrgrbrbbobvbobrgvroooovorvgggbgobbbbbbgorrrvvrrggvbggobroggoggrrogvoogorrgrgrbggbbggbrrobbrrbrggogorvgggvrgoggbrooggovorggoorvrgooovbggorvggrbrorbbrvoovogobgobgvbgbggrrgorrrorvogbrobogggrrgorgbrooorgrvrgrggobggrgrrbggobrrvrgbrbobbvorrbboobbrgvoogrrrrgoorgbobvbvgbrvggvoorvggvorgggvrrbgbroborgrgggoooobborggorvbgvrrvbgobogbogogrrgoggvbogrbvgvg"
    example1.append(problem)
    example2.append(problem)

    d = {}
    for c in list(set(line)):
        d[c] = [ a for a in range(len(line)) if line[a]==c ]

    dist = {}
    for c1 in line:
        for c2 in line:
            i1 = line.index(c1)
            i2 = line.index(c2)
            if i2>i1:
                dist[c1+c2] = i2-i1
            else:
                dist[c1+c2] = len(line)-i1+i2


    print("PART #1")
    for e in example1:
        e = "r"+e
        s = 0
        for i2 in range(len(e)-1):
            s += dist[e[i2:i2+2]]
        print(s)



    print("PART#2")
    for e in example2:
        e = "r"+e
        e_ = list(set(e))
        s = 6* (len(e)-len(e_))
        e_ = [(line.index(c), c) for c in e_]
        e_.sort()
        e_ = e_[0][1] + "".join([c[1] for c in e_[:0:-1]])
        for i in range(len(e_)-1):
            s+= dist[e_[i:i+2]]
        print(e_ , s)



  


main()