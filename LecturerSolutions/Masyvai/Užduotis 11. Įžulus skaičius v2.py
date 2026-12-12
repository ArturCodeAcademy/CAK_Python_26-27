import sys

sys.stdin = open('U1.txt', 'r')
sys.stdout = open('U1rez.txt', 'w')

n = int(input())
arr = list(map(int, input().split()))
arr2 = []

if arr[0] > arr[1] and arr[0] > 0:
    arr2.append(arr[0])

if arr[-1] > arr[-2] and arr[-1] > 0:
    arr2.append(arr[-1])

for i in range(1, n-1):
    if arr[i] > arr[i-1] and arr[i] > arr[i+1] and arr[i] > 0:
        arr2.append(arr[i])

if len(arr2) > 0:
    print(min(arr2))
else:
    print("NO")
