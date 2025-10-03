codigo1, qtd1, valor1 = input('Digite o código, quantidade e valor do primeiro item (separados por espaço): ').split()
qtd1 = int(qtd1)
valor1 = float(valor1)

codigo2, qtd2, valor2 = input('Digite o código, quantidade e valor do segundo item (separados por espaço): ').split()
qtd2 = int(qtd2)
valor2 = float(valor2)

total = (qtd1 * valor1) + (qtd2 * valor2)

print(f"VALOR A PAGAR: R$ {total:.2f}")
