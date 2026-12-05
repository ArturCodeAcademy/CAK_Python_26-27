import sys

sys.stdin = open('U1.txt', 'r')
sys.stdout = open('U1rez.txt', 'w')

n = int(input())
arr = sorted(map(int, input().split()))
arr.reverse()

for i in range(n + 1):
    if i == n or arr[i] <= 0:
        if i == 0:
            print("NO")
            break
        print(f"{sum(arr[:i]) / i:.2f}")
        break



