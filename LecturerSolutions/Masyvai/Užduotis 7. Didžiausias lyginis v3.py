import sys

sys.stdin = open('U1.txt', 'r')
sys.stdout = open('U1rez.txt', 'w')

n = int(input())
arr = list(map(int, input().split()))
arr2 = []
for i in range(n):
    if arr[i] % 2 == 0:
        arr2.append(arr[i])

if len(arr2) > 0:
    print(max(arr2))
else:
    print("Ne")