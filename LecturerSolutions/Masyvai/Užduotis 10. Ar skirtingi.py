import sys

sys.stdin = open('U1.txt', 'r')
sys.stdout = open('U1rez.txt', 'w')

n = int(input())
arr = sorted(map(int, input().split()))
for i in range(n - 1):
    if arr[i] == arr[i + 1]:
        print("NE")
        break
else:
    print("TAIP")