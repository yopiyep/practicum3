x, y, n = map(int, input().split())
z = (y * n)//100
print(x * n + z, 'Руб.', (y * n) % 100)