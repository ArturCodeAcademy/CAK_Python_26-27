import sys

sys.stdin = open('U1.txt', 'r')
sys.stdout = open('U1rez.txt', 'w')

n = int(input())
arr = list(map(int, input().split()))
s = 0
k = n - 2
for i in range(1, n - 1):
    s += arr[i]
print(f"{s / k:.3f}")