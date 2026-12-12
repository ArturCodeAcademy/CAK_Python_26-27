import sys

sys.stdin = open('U1.txt', 'r')
sys.stdout = open('U1rez.txt', 'w')

n = int(input())
arr = sorted(map(int, input().split()), reverse=True)

for i in range(len(arr)):
    if arr[i] % 2 == 0:
        print(arr[i])
        break
else:
    print("Ne")
