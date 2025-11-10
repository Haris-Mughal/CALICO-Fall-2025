def solve(W1: str, W2: str) -> str:
    """
    Return the string containing the word you should say

    W1: the second-to-last word said 
    W2: the last word said
    """

    def bizzfuzz_value(n: int) -> str:
        if n < 0:
            return "rizzruzz"
        if n % 15 == 0:
            return "bizzfuzz"
        if n % 3 == 0:
            return "bizz"
        if n % 5 == 0:
            return "fuzz"
        return str(n)

    possible_W_1 = []
    possible_W_2 = []

    for i in range(-100, 101):
        if bizzfuzz_value(i) == W1:
            possible_W_1.append(i)
        if bizzfuzz_value(i) == W2:
            possible_W_2.append(i)

    valid_pairss = []
    for n1 in possible_W_1:
        if (n1 + 1) in possible_W_2:
            valid_pairss.append(n1)

    if len(valid_pairss) != 1:
        return "crap"

    n2 = valid_pairss[0] + 1
    n3 = n2 + 1
    return bizzfuzz_value(n3)


def main():
    T = int(input())
    for _ in range(T):
        W1 = input().strip()
        W2 = input().strip()
        print(solve(W1, W2))


if __name__ == '__main__':
    main()
