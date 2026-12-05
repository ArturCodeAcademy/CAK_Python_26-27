import sys

sys.stdin = open('U1.txt', 'r')
sys.stdout = open('U1rez.txt', 'w')

n = int(input())
arr = list(map(int, input().split()))
print(f"{(arr[-1] + arr[-2] + arr[-3]) / 3:.3f}")