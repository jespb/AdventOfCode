

from collections import defaultdict

def minabove(a, v):
    for e in v:
        if e>a:
            return e
    return v[0]

def main():
    line = "roygbv"
    print(line)

    example = ["obbvb", "roygbv", "vbgyor", "vvvvvv", "vgrgbgrrbgrobgbrvrgrbrooggrggggoggrorrgvvgrrovgvgbgbrgvbrgoroggrrrrorrrogbrogogrggbrrrovggbrrvrogvrgbboogrbbvvoorvggrbbooorbbovroobrorrgogbgggggorbogbbrbrooogbrvgvoogovvobborgvgvgovrgbvobgogrvroorbgrbgrroogorvggrogvrrvoogooggobobrrgborgvrogbgbvvrvgvoobrborrbgrbrbgvvgogoovbooororovgrrgrgbbgggroovoorrrrorvbrbrrobrggrrrbgogogggvvgrvbbrooggbbbobrroggggorovbbrgrovggogogogrbgvgbgobvrbbobgogvorvbbogorobvvovrorvororgbogorggvgborrrrrvoggoogogrvogorrggrrgbvbobgovrrbrrrbrgorbrvogovvgrgvbrbvbbbbrvoobogrbrogbgroborbrrobrgoorbrovorvobgbggbbgoborggorgorovrbobgbggogoogrborrorvrggbggobbbrbgrrggbggrrggvrbvrroovvgrrbbrrororgbbgobvogoorogvgogvgrorrogrgbrgroggovborgbrobbgogvvvbrgrrgbbrvrorrvvbrvorgbbbooroobbbooorvrgvgbggogggorgrrgrbgbbooobgbrrgrbrbbobvbobrgvroooovorvgggbgobbbbbbgorrrvvrrggvbggobroggoggrrogvoogorrgrgrbggbbggbrrobbrrbrggogorvgggvrgoggbrooggovorggoorvrgooovbggorvggrbrorbbrvoovogobgobgvbgbggrrgorrrorvogbrobogggrrgorgbrooorgrvrgrggobggrgrrbggobrrvrgbrbobbvorrbboobbrgvoogrrrrgoorgbobvbvgbrvggvoorvggvorgggvrrbgbroborgrgggoooobborggorvbgvrrvbgobogbogogrrgoggvbogrbvgvg"]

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
                dist[c1+c2] = len(line)-i2+i1


    for e in example[:1]:
        e = "r"+e
        

        s = 0
        for i2 in range(len(e)-1):
            print(e[i2:i2+2], dist[e[i2:i2+2]])
            s += dist[e[i2:i2+2]]

        print(s)


  


main()