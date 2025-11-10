def solve(N: int, M: int, G: list[str]) -> int:
    cover_depth = [set() for _ in range(M)]

    for i in range(N):
        for j in range(M):
            if G[i][j] != '.':
                d = int(G[i][j])
                for k in range(1, d + 1):
                    cover_depth[j].add(k)

    return sum(len(s) for s in cover_depth)


def main():
    import sys
    lines = [line.strip() for line in sys.stdin if line.strip()]
    T = int(lines[0])
    indx = 1
    for _ in range(T):
        N, M = map(int, lines[indx].split())
        indx += 1
        G = lines[indx:indx + N]
        indx += N
        print(solve(N, M, G))


if __name__ == '__main__':
    main()
