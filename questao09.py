nome = input('nome:')
salario_fixo = float(input('salario:'))
vendas = float(input('vendas:'))
comissao = vendas * 0.15
total = salario_fixo + comissao
print(f"TOTAL = R$ {total:.2f}")