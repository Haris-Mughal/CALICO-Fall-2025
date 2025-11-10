def solve(E: str, Y: int, M: int, D: int) -> str:
    gta_6 = (2026, 11, 19)
    eventt = (Y, M, D)

    if eventt < gta_6:
        return f"we got {E} before gta6"
    else:
        return f"we got gta6 before {E}"


def main():
    T = int(input())
    
    for _ in range(T):
        E = input().strip()
        Y, M, D = map(int, input().split())
        print(solve(E, Y, M, D))


if __name__ == '__main__':
    main()
