N = int(input())
sequence = list(map(int, input().split()))

# sequence[i] < sequence[j]
# sequence[i] > sequence[k]
answer = 0

for i in range(N-2):
    cnt = 0

    for j in range(N-1, i, -1):
        if sequence[i] > sequence[j]:
            cnt += 1

        elif sequence[i] < sequence[j]:
            answer += cnt

print(answer)