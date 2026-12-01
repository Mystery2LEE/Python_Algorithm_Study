from collections import deque

H, K, R = map(int, input().split())
tasks = [list(map(int, input().split())) for _ in range(1 << H)]

leaf = 1 << H
tree = [deque() for _ in range(leaf * 2)]

for day in range(1, R + 1):
    # 1. 부서장과 중간 직원의 업무 처리
    for i in range(1, leaf):
        if day % 2 == 1:
            child = i * 2
        else:
            child = i * 2 + 1

        if tree[child]:
            tree[i].append(tree[child].popleft())

    # 2. 말단 직원의 업무 처리
    if day <= K:
        for i in range(leaf):
            tree[leaf + i].append(tasks[i][day - 1])

print(sum(tree[1]))