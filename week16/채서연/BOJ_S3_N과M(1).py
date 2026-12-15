N, M = map(int, input().split())

arr = []
visited = [False] * (N + 1)

def dfs():
    if len(arr) == M:
        print(*arr)
        return

    for i in range(1, N + 1):
        if not visited[i]:
            # 1. 방문 처리
            visited[i] = True
            # 2. arr에 숫자 추가
            arr.append(i)
            dfs()

            # 3. arr에서 마지막 숫자 제거
            item = arr.pop()
            # 4. 방문 처리 해제
            visited[item] = False
dfs()