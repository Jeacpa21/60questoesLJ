X = int(input())
Y = int(input())

inicio = min(X, Y) + 1
fim = max(X, Y)

soma_impares = 0
for num in range(inicio, fim):
    if num % 2 != 0:
        soma_impares += num

print(soma_impares)
