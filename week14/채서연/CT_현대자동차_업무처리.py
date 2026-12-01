from collections import deque

H, K, R = map(int, input().split())

tasks = [list(map(int, input().split())) for _ in range(1 << H)]

# Please write your code here.

# 전체 직원 수
N = 2 ** (H + 1) - 1
# 말단 직원 시작 인덱스
leaf = 2**H
# 직원별 [왼쪽 대기 업무, 오른쪽 대기 업무]
work = [[deque(), deque()] for _ in range(N+1)]

# 말단 직원 업무 저장
for i in range(leaf, N + 1):
    work[i][0] = deque(tasks[i - leaf])

# 업무 날짜 하루씩 증가시킬 것임
cnt = 0
answer = 0

while cnt < R:
    cnt += 1

    # cnt가 홀수면 왼쪽(0)에 저장, 짝수면 오른쪽(1)에 저장
    direction = (cnt + 1) % 2

    # 부서장부터 말단 직원까지 순서대로 처리
    for i in range(1, N + 1):

        # 부서장이 맡은 업무가 있을 때
        if i == 1:
            if work[i][direction]:
                answer += work[i][direction].popleft()

        # 중간 직원 업무 있을 때
        elif i < leaf:
            if work[i][direction]:
                task = work[i][direction].popleft()
                # 직속 상사에 업무 넘기기
                # i%2가 짝수면 i가 상사의 왼쪽 아래 있음.
                work[i // 2][i % 2].append(task)

        # 말단 직원
        else:
            if work[i][0]:
                task = work[i][0].popleft()

                work[i // 2][i % 2].append(task)

print(answer)
