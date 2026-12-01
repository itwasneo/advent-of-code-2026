from collections import Counter
from heapq import nsmallest
from math import prod

with open("data.txt", "r") as file:
    d = Counter(line.strip() for line in file)
    print(prod(int(k) for k, v in d.most_common(3)))
    print(prod(int(k) for k, v in nsmallest(3, d.items(), key=lambda x: x[1])))
