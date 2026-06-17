t = int(input())

for _ in range(t):
    n = int(input())

    result = 0

    for _ in range(n):
        doll = int(input())
        result ^= doll

    print(result)
    