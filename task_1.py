import time


def find_coins_greedy(amount, coins):
    result: dict[int, int] = {}
    remaining = amount
    for coin in coins:
        if remaining <= 0:
            break
        count = remaining // coin
        if count:
            result[coin] = count
            remaining -= coin * count
    return result


def find_min_coins(amount, coins):
    if amount <= 0 or not coins:
        return {}

    inf = amount + 1
    dp = [inf] * (amount + 1)
    last = [0] * (amount + 1)
    dp[0] = 0

    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                last[i] = coin

    if dp[amount] >= inf:
        return {}

    counts: dict[int, int] = {}
    x = amount
    while x > 0:
        c = last[x]
        counts[c] = counts.get(c, 0) + 1
        x -= c

    return {c: counts[c] for c in sorted(counts)}


def main():
    coins = [50, 25, 10, 5, 2, 1]
    amount = 113
    print(find_coins_greedy(amount, coins))
    print(find_min_coins(amount, coins))

    amounts = [113, 1000, 20000, 100000]
    for amount in amounts:
        print(f"Сума: {amount}")
        t0 = time.perf_counter()
        find_coins_greedy(amount, coins)
        t_greedy = time.perf_counter() - t0

        t0 = time.perf_counter()
        find_min_coins(amount, coins)
        t_dp = time.perf_counter() - t0

        print(f"Жадібний: {t_greedy*1000:.6f} ms")
        print(f"Динамічне програмування: {t_dp*1000:.2f} ms")


if __name__ == "__main__":
    main()
