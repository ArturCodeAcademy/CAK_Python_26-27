import sys

sys.stdin = open('U1.txt', 'r')
sys.stdout = open('U1rez.txt', 'w')

n = int(input())
arr = list(map(int, input().split()))
print(f"{(sum(arr) - arr[0] - arr[-1]) / (n - 2):.3f}")