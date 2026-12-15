n, m = map(int, input().split())

grid = [list(map(int, input().split())) for _ in range(n)]

points = []
for _ in range(m):
    x, y = map(int, input().split())
    points.append((x - 1, y - 1))

point_set = set(points)
visited = [[False] * n for _ in range(n)]

dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]

answer = 0


def dfs(x, y, idx):
    global answer

    # 필수 방문 지점 확인
    if (x, y) == points[idx]:
        idx += 1

        if idx == m:
            answer += 1
            return

    elif (x, y) in point_set:
        return

    # 방문 처리
    visited[x][y] = True

    # 상하좌우 탐색
    for i in range(4):
        nx = x + dx[i]
        ny = y + dy[i]

        if 0 <= nx < n and 0 <= ny < n:
            if grid[nx][ny] == 0 and not visited[nx][ny]:
                dfs(nx, ny, idx)

    # 백트래킹
    visited[x][y] = False


dfs(points[0][0], points[0][1], 0)

print(answer)