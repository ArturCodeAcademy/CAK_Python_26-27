import sys

sys.stdin = open('U1.txt', 'r')
sys.stdout = open('U1rez.txt', 'w')

n = int(input())
arr = list(map(int, input().split()))
odd = 0
even = 0

for i in range(len(arr)):
    if arr[i] % 2 == 0:
        even += 1
    else:
        odd += 1

if odd == 1:
    print("NELYGINIS")
else:
    print("LYGINIS")