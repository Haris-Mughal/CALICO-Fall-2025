def solve(K: int) -> str:
    """
    Return the name of the winning player for K turns assuming optimal play.
    """
    if K == 1 or K % 3 == 0:
        return "Oski"
    else:
        return "Big Ben"


def main():
    T = int(input())
    for _ in range(T):
        K = int(input())
        print(solve(K))


if __name__ == '__main__':
    main()
