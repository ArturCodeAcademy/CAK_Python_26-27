import sys

sys.stdin = open('U1.txt', 'r')
sys.stdout = open('U1rez.txt', 'w')

n = int(input())
arr = list(map(int, input().split()))

first_found = False
s = 0

if arr[0] > arr[1] and arr[0] > 0:
    first_found = True
    s = arr[0]

if arr[-1] > arr[-2] and arr[-1] > 0:
    if not first_found or arr[-1] < s:
        first_found = True
        s = arr[-1]

for i in range(1, n-1):
    if arr[i] > arr[i-1] and arr[i] > arr[i+1] and arr[i] > 0:
        if not first_found or arr[i] < s:
            first_found = True
            s = arr[i]

if first_found:
    print(s)
else:
    print("NO")