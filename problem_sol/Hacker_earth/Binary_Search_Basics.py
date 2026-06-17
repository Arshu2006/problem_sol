n = int(input())

arr = list(map(int, input().split()))

sorted_arr = sorted(arr)

rank = {}

for i in range(n):
    rank[sorted_arr[i]] = i + 1

q = int(input())

for _ in range(q):
    x = int(input())
    print(rank[x])