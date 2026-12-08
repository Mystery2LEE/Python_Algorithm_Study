N = int(input())
sequence = list(map(int, input().split()))

# Please write your code here.
count = 0
for i in range(len(sequence)-2):
    num = 0
    for j in range(len(sequence)-1, i, -1):
        if sequence[i] < sequence[j]:
            count += num
        if sequence[i] > sequence[j]:
            num += 1
print(count)