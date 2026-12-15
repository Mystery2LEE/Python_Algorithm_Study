n, m = map(int, input().split())

grid = [list(map(int, input().split())) for _ in range(n)]

points = []

for _ in range(m):
    x, y = map(int, input().split())
    points.append((x - 1, y - 1))

# Please write your code here.
answer = 0

dir = [[-1,0],[1,0],[0, 1], [0, -1]]
visited = [[False for _ in range(n)] for _ in range(n)]
visited[points[0][0]][points[0][1]] = True

def dfs (r, c, count):
    global answer
    if count == m:
        answer += 1
        return

    for i in range(4):
        nr = r + dir[i][0] 
        nc = c + dir[i][1] 
        if nr >= 0 and nr < n and nc >= 0 and nc < n and grid[nr][nc] == 0 and not visited[nr][nc]:
            visited[nr][nc] = True
            if points[count][0] == nr and points[count][1] == nc:
                dfs(nr, nc, count + 1)
            else :
                dfs(nr, nc, count)
            visited[nr][nc] = False

dfs(points[0][0], points[0][1], 1)
print(answer)
