'''
AoC 2026 Day 1 Parts 1 & 2
'''

from collections import Counter
from math import prod
from sys import argv

def main():
    with open(argv[1]) as f:
        ids = Counter([int(x) for x in f.readlines()])

    most = prod([x[0] for x in ids.most_common(3)])
    least = prod([x[0] for x in ids.most_common()[:-4:-1]])

    print(f'Day 1: {most}\nDay 2: {least}')

if __name__ == '__main__':
    main()
