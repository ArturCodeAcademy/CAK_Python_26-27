import sys

sys.stdin = open('U1.txt', 'r')
sys.stdout = open('U1rez.txt', 'w')

n = int(input())
arr = list(map(int, input().split()))
count_positive = 0
sum_positive = 0

for i in range(n):
    if arr[i] > 0:
        count_positive += 1
        sum_positive += arr[i]

if count_positive > 0:
    print(f"{sum_positive / count_positive:.2f}")
else:
    print("NO")