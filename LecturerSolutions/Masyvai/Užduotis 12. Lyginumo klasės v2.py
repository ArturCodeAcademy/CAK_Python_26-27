import sys

sys.stdin = open('U1.txt', 'r')
sys.stdout = open('U1rez.txt', 'w')

n = int(input())
a, b, c, *rest = list(map(int, input().split()))

if a % 2 + b % 2 + c % 2 >= 2:
    print("NELYGINIS")
else:
    print("LYGINIS")