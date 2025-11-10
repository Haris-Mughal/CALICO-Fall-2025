def solve(N: int, M: int, X: list[int], Y: list[int], Z: list[int]) -> int:
    """
    Return the minimum amount of extra money needed to pay off all debts
    N: number of people
    M: number of debts
    X[i]: person in debt
    Y[i]: person who is owed the debt
    Z[i]: amount of money that is owed
    """
    
    def create_the_graph():
        debts = {}
        for i in range(1, N + 1):
            debts[i] = {}
        
        for i in range(M):
            debtor = X[i]
            creditor = Y[i]
            amount = Z[i]
            
            if creditor not in debts[debtor]:
                debts[debtor][creditor] = 0
            debts[debtor][creditor] += amount
        
        return debts
    
    debt_graph = create_the_graph()
    
    net_balance = [0] * (N + 1)
    
    for debtor in range(1, N + 1):
        for creditor, amount in debt_graph[debtor].items():
            net_balance[debtor] -= amount 
            net_balance[creditor] += amount
    
    total_money_needed = 0
    for i in range(1, N + 1):
        if net_balance[i] > 0:
            total_money_needed += net_balance[i]
    
    return total_money_needed


def main():
    T = int(input())
    for _ in range(T):
        N, M = map(int, input().split())
        X, Y, Z = [], [], []
        for _ in range(M):
            x, y, z = map(int, input().split())
            X.append(x)
            Y.append(y)
            Z.append(z)
        print(solve(N, M, X, Y, Z))


if __name__ == '__main__':
    main()
