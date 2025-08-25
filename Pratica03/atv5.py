ano = int(input("Ano: "))

bissexto = (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0)

print("Bissexto" if bissexto else "Não bissexto")
