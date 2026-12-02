from collections import Counter

with open("data.txt", "r") as file:
    tb = {'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}
    t = 0
    prev = 'r'
    while c := file.read(1):
        if c == '\n': continue
        t += (tb[c] - tb[prev]) % 6 or 6
        prev = c

    print(t)

# roygbv
with open("data.txt", "r") as file:
    d = Counter(file.read().replace("\n", ""))
    t = 0
    for v in d.values():
        t += (v - 1) * 6

    # first r jump +6
    # r to v +5
    # v to b +5
    # b to y +4
    # y to o +5
    t += 25 
    print(t)
