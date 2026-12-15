n, m = map(int, input().split())

grid = [list(map(int, input().split())) for _ in range(n)]

points = []
for _ in range(m):
    x, y = map(int, input().split())
    points.append((x - 1, y - 1))

# Please write your code here.
result = 0
rc = [(1, 0), (-1, 0), (0, 1), (0, -1)]
visited = [[False] * n for _ in range(n)]


def dfs(x, y, idx):
    global result
    # 포인트 도착했을 때 다음 인덱스 다음 포인트로 이동
    if (x, y) == points[idx]:
        idx += 1

    if idx == m:
        result += 1
        return

    # 방문 순서 잘못됐을 때
    if (x, y) in points[idx:]:
        return

    for r, c in rc:
        nr, nc = x + r, y + c

        if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] != 1 and not visited[nr][nc]:
            visited[nr][nc] = True
            dfs(nr, nc, idx)
            visited[nr][nc] = False

cx, cy = points[0]
visited[cx][cy] = True
dfs(cx, cy, 1)
print(result)