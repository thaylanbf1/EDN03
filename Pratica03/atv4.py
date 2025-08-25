temp = float(input("Temperatura: "))
origem = input("Unidade de origem (C/F/K): ").strip().upper()
destino = input("Converter para (C/F/K): ").strip().upper()

def to_celsius(val, u):
    if u == "C": return val
    if u == "F": return (val - 32) * 5/9
    if u == "K": return val - 273.15
    raise ValueError("Unidade inválida")

def from_celsius(val_c, u):
    if u == "C": return val_c
    if u == "F": return val_c * 9/5 + 32
    if u == "K": return val_c + 273.15
    raise ValueError("Unidade inválida")

if origem not in {"C","F","K"} or destino not in {"C","F","K"}:
    print("Unidade inválida")
else:
    # checagem simples de zero absoluto na unidade de origem
    if (origem == "C" and temp < -273.15) or (origem == "K" and temp < 0):
        print("Temperatura abaixo do zero absoluto")
    else:
        c = to_celsius(temp, origem)
        convertido = from_celsius(c, destino)
        print(f"{temp:.2f}{origem} = {convertido:.2f}{destino}")
