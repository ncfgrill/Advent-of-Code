'''
AoC 2018 Day 3 Parts 1 & 2
'''

from math import prod
from sys import argv

fabric = [[0 for x in range(1000)] for x in range(1000)]

def cover(claim):
    global fabric

    space = [int(s) for s in claim[0][:-1].split(',')]
    size = [int(s) for s in claim[1].split('x')]

    i = space[1]
    w, h = size[0], size[1]
    y = i + h

    while i < y:
        j = space[0]
        z = j + w
        while j < z:
            fabric[i][j] += 1
            j += 1
        i += 1

def sum_cover():
    s = 0
    for i in fabric:
        for j in i:
            if j > 1: s += 1

    return s

def check_cover(claim):
    space = [int(s) for s in claim[0][:-1].split(',')]
    size = [int(s) for s in claim[1].split('x')]

    x, y = space[1], space[0]
    w, h = size[1], size[0]

    s = 0
    for i in range(x,x+w):
         for j in range(y,y+h):
             s += fabric[i][j]

    return s == w * h

def main():
    with open(argv[1]) as f:
        claims = [line for line in f.readlines()]


    for claim in claims:
        cover(claim.strip().split()[2:])

    id = None
    for claim in claims:
        claim = claim.strip().split(' ')
        if check_cover(claim[2:]):
            id = claim[0][1:]
            break

    print(f'Day 1: {sum_cover()}\nDay 2: {id}')

if __name__ == '__main__':
    main()
