from collections import deque
 
H, K, R = map(int, input().split())

tasks = [list(map(int, input().split())) for _ in range(1 << H)]

# Please write your code here.

N = 2 ** H
tree = [None] * (2 * N)
for j in range(1, N):
    tree[j] = [deque(), deque()]         
for j in range(N, 2 * N):
    tree[j] = deque(tasks[j - N])     

result = 0
for day in range(1, R + 1):
    for j in range(1, 2 * N):          
        q = tree[j] if j >= N else tree[j][0 if day % 2 else 1]
        if not q:
            continue
        x = q.popleft()
        if j == 1:
            result += x
        else:
            tree[j // 2][j % 2].append(x)

print(result)