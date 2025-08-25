nome = input().strip()
salario_fixo = float(input())
vendas = float(input()
               )
total = salario_fixo + 0.15 * vendas

print(f"TOTAL = R$ {total:.2f}")