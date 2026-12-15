n, m = map(int, input().split())

grid = [list(map(int, input().split())) for _ in range(n)]

points = []
for _ in range(m):
    x, y = map(int, input().split())
    points.append((x - 1, y - 1))

# Please write your code here.

visited = [[False] * n for _ in range(n)]

answer = 0

dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]


def dfs(x, y, idx):
    global answer

    # 모든 지점을 순서대로 방문한 경우
    if idx == m:
        answer += 1
        return

    for d in range(4):
        nx = x + dx[d]
        ny = y + dy[d]

        # 범위 확인
        if nx < 0 or nx >= n or ny < 0 or ny >= n:
            continue

        # 벽이거나 이미 방문한 칸이면 제외
        if grid[nx][ny] == 1 or visited[nx][ny]:
            continue

        next_idx = idx

        # 다음 방문 지점인지 확인
        if (nx, ny) == points[idx]:
            next_idx += 1

        visited[nx][ny] = True

        dfs(nx, ny, next_idx)

        # 백트래킹
        visited[nx][ny] = False


# 첫 번째 지점에서 시작
sx, sy = points[0]
visited[sx][sy] = True

dfs(sx, sy, 1)

print(answer)