def solve(A: int, P: list[float]) -> None:
    """
    P: list of floating point numbers. Each floating point number represents 
    the probability between 0 and 1 of a successful reaction.

    A: number of announcements

    Prints a sequence of actions to standard output that represents the best
    strategy to maximize the number of successful reactions.
    """
    for i in range(A):
        probab = P[i]
        if probab >= 0.8:
            n_reacts = 1
        elif probab >= 0.5:
            n_reacts = 3
        elif probab >= 0.2:
            n_reacts = 2
        else:
            n_reacts = 5

        for _ in range(n_reacts):
            print("REACT")
        print("NEXT")


def main():
    A = int(input().strip())
    P = []
    for _ in range(A):
        line = input().strip()
        if line: 
            P.append(float(line))
    solve(A, P)


if __name__ == '__main__':
    main()
