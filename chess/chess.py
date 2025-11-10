from collections import defaultdict
import sys

def check_line_attack(coords):
    attacks = 0
    n = len(coords)
    for i in range(n):
        if i > 0:
            attacks += 1
        if i < n - 1:
            attacks += 1
    return attacks

def solve(N, M, K, P):
    rows = defaultdict(list)
    cols = defaultdict(list)
    diag1 = defaultdict(list)
    diag2 = defaultdict(list)

    for t, x, y in P:
        rows[y].append((x, t))
        cols[x].append((y, t))
        diag1[x+y].append((x, t))
        diag2[x-y].append((x, t))

    attacks = 0

    for y, pieces in rows.items():
        line = sorted([x for x, t in pieces if t in ('R','Q')])
        attacks += check_line_attack(line)

    for x, pieces in cols.items():
        line = sorted([y for y, t in pieces if t in ('R','Q')])
        attacks += check_line_attack(line)

    for d, pieces in diag1.items():
        line = sorted([x for x, t in pieces if t in ('B','Q')])
        attacks += check_line_attack(line)

    for d, pieces in diag2.items():
        line = sorted([x for x, t in pieces if t in ('B','Q')])
        attacks += check_line_attack(line)

    return attacks

def main():
    try:
        with open("input.txt", "r") as f:
            lines = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        lines = [line.strip() for line in sys.stdin if line.strip()]

    T = int(lines[0])
    idx = 1
    for _ in range(T):
        N, M = map(int, lines[idx].split())
        idx += 1
        K = int(lines[idx])
        idx += 1
        P = []
        for _ in range(K):
            temp = lines[idx].split()
            P.append((temp[0], int(temp[1]), int(temp[2])))
            idx += 1
        print(solve(N, M, K, P))

if __name__ == '__main__':
    main()
