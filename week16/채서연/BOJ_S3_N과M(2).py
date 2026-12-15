N, M = map(int, input().split())

arr = []
visited = [False] * (N + 1)
def dfs(start):
    if len(arr) == M:
        print(*arr)
        return

    for i in range(start, N + 1):
        if not visited[i]:
            arr.append(i)
            dfs(i+1)

            arr.pop()
dfs(1)