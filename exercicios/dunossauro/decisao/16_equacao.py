# Se a == 0: não é do 2º grau, encerra
# Se dt < 0: sem raízes reais, encerra
# Se dt == 0: uma raiz real, exibe
# Se dt > 0: duas raízes reais, exibe

a = float(input("Digite o valor de a: "))

if a == 0:
    print("A equação não é de segundo grau.")
else:
    b = float(input("Digite o valor de b: "))
    c = float(input("Digite o valor de c: "))

    dt = b**2 - 4 * a * c

    if dt < 0:
        print("Sem raízes reais.")
    elif dt == 0:
        x = -b / (2 * a)
        print(f"Valor da raiz: {x}")
    else:
        raiz_dt = dt**0.5
        x1 = (-b + raiz_dt) / (2 * a)
        x2 = (-b - raiz_dt) / (2 * a)
        print(f"Duas raízes: {x1} e {x2}")