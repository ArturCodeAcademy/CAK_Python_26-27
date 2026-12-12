import sys

sys.stdin = open('U1.txt', 'r')
sys.stdout = open('U1rez.txt', 'w')

n = int(input())
arr = set(map(int, input().split()))

if len(arr) == n:
    print("TAIP")
else:
    print("NE")
