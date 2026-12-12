import sys

sys.stdin = open('U1.txt', 'r')
sys.stdout = open('U1rez.txt', 'w')

n = int(input())
arr = list(map(int, input().split()))

for i in range(n):
    for j in range(n):
        if arr[i] == arr[j] and i != j:
            print("NE")
            exit()

print("TAIP")