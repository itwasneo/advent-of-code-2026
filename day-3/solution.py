from itertools import combinations

with open("data.txt", "r") as file:
    w = len(file.readline().strip())
    h = 0
    d = ""
    file.seek(0)
    while line := file.readline():
        if line != "\n":
            d += line.strip()
            h += 1
    
    c_l = -1 # tracking current line
    n = 0 # number of squares
    for i, v in enumerate(d):
        if i % w == 0:
            c_l += 1
            if c_l == h: # don't check the last line
                break
        if v == '#':
            for j in range(i+1, (c_l+1)*w):
                if d[j] == '#':
                    s = j - i # square width/height
                    if i + s * w + s < len(d) and d[i + s * w] == '#' and d[i + s * w + s] == '#':
                        n += 1
                    
    print(n)

    file.seek(0)
    trees = set()

    for i, line in enumerate(file.readlines()):
        for j, v in enumerate(line):
            if v == '#':
                trees.add((i,j))

    n = 0
    for t1, t2 in combinations(sorted(trees), 2):
        dx = t2[1] - t1[1]
        dy = t2[0] - t1[0]

        t3 = (t2[0] + dx, t2[1] - dy)
        t4 = (t1[0] + dx, t1[1] - dy)

        if t3 in trees and t4 in trees:
            n += 1

    print(n/2)
