import sys

sys.stdin = open('U1.txt', 'r')
sys.stdout = open('U1rez.txt', 'w')

n = int(input())
arr = list(map(int, input().split()))
index = -1
for i in range(n):
    if arr[i] % 2 == 0:
        if index == -1 or arr[i] > arr[index]:
            index = i

if index != -1:
    print(arr[index])
else:
    print("Ne")