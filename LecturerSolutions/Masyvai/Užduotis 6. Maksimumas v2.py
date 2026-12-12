import sys

sys.stdin = open('U1.txt', 'r')
sys.stdout = open('U1rez.txt', 'w')

n = int(input())
arr = list(map(int, input().split()))

max_val = arr[0]
for i in range(1, n):
    if arr[i] > max_val:
        max_val = arr[i]
print(max_val)