import math

def questao1_ex():
    print("if ______________:    \nresultado = (h / 3) * (AB + Ab + math.sqrt(AB * Ab))\n  print(f\"O resultado é:{resultado}\") \nelse: \n  print(\"Não foi possível calcular, pois: ________.\")")
    print("Alternativas: \n1. Ab > 0 and AB > 0 \n2. AB > 0 \n3. h > 0 \n4. Ab > 0")
    while True:
        indice = input("Digite sua resposta: ")
        if indice == '1':
            print("Resposta certa, pois: as áreas das bases devem ser positivas.")
            questao1_resp()
            return True
        elif indice in ['2', '3', '4']:
            print("Resposta errada, pois faltam condições para garantir o cálculo.")
            return False
        else:
            print("Valor inválido. Digite uma das opções válidas (1, 2, 3 ou 4).")

def questao1_resp():
    h = 5
    AB = 10
    Ab = 6
    print("Com h = 5, AB = 10 e Ab = 6:")
    resultado = (h / 3) * (AB + Ab + math.sqrt(AB * Ab))
    print(f"O resultado é: {resultado}")

def questao2_ex():
    print("if ____________:\n  resultado = (4/3) * 3.14 * r ** 3\n  print(f\"O resultado é:{resultado}\")\nelse:\n  print(\"Não é possível calcular.\")")
    print("Alternativas: \n1. r > 0 \n2. r < 0 \n3. r <= 0 \n4. r != 0")
    while True:
        indice = input("Digite sua resposta: ")
        if indice == '1':
           print("Resposta certa, pois: o raio deve ser positivo.")
           questao2_resp()
           return True
        elif indice in ['2', '3', '4']:
           print("Resposta errada, pois o raio negativo ou zero não é válido.")
           return False
        else:
           print("Valor inválido. Digite uma das opções válidas (1, 2, 3 ou 4).")

def questao2_resp():
    r = 8
    print("Com r = 8:")
    resultado = (4/3) * 3.14 * r **3
    print(f"O resultado é:{resultado}")

def questao3_ex():
    print("if _______________________________:\n  resultado = math.comb(n, p)\n  print(f\"O resultado é:{resultado}\")\nelse:\n  print(\"Não é possível calcular.\")")
    print("Alternativas: \n1. n > p \n2. p <= n and n > 0 and p > 0 (inteiros) \n3. n < p \n4. p > n")
    while True:
        indice = input("Digite sua resposta: ")
        if indice == '2':
           print("Resposta certa, pois n e p devem ser inteiros e p ≤ n.")
           questao3_resp()
           return True
        elif indice in ['1', '3', '4']:
           print("Resposta errada, pois não atende às condições da combinação.")
           return False
        else:
           print("Valor inválido. Digite uma das opções válidas (1, 2, 3 ou 4).")

def questao3_resp():
    n = 5
    p = 3
    print(f"Com n = {n} e p = {p}:")
    resultado = math.comb(n,p)
    print(f"O resultado é:{resultado}")

def questao4_ex():
    print("denominador = 1 + tgA * tgB\nif _______________:\n  resultado = (tgA - tgB) / denominador\n  print(f\"O resultado é:{resultado}\")\nelse:\n  print(\"Não é possível calcular.\")")
    print("Alternativas: \n1. denominador == 0 \n2. denominador < 0 \n3. denominador > 0 \n4. denominador != 0")
    while True:
        indice = input("Digite sua resposta: ")
        if indice == '4':
           print("Resposta certa, pois o denominador não pode ser zero para evitar divisão por zero.")
           questao4_resp()
           return True
        elif indice in ['1', '2', '3']:
           print("Resposta errada, pois o denominador zero ou negativo pode invalidar o cálculo.")
           return False
        else:
           print("Valor inválido. Digite uma das opções válidas (1, 2, 3 ou 4).")

def questao4_resp():
    tgA = 0.5
    tgB = 0.3
    denominador = 1 + tgA * tgB
    if denominador != 0:
        resultado = (tgA - tgB) / denominador
        print(f"O resultado é:{resultado}")
    else:
        print("Não é possível calcular.")

def questao5_ex():
    print("if ____________________________:\n  resultado = (x**2) / (a**2) + (y**2) / (b**2)\n  print(f\"O resultado é:{resultado}\")\nelse:\n  print(\"Tente novamente.\")")
    print("Alternativas: \n1. a != b \n2. a > 0 and b > 0 \n3. a != b and a > 0 and b > 0 \n4. x > 0 and y > 0")
    while True:
        indice = input("Digite sua resposta: ")
        if indice == '3':
           print("Resposta certa, pois a e b devem ser positivos e diferentes.")
           questao5_resp()
           return True
        elif indice in ['1', '2', '4']:
           print("Resposta errada, pois falta alguma condição para a equação da elipse.")
           return False
        else:
           print("Valor inválido. Digite uma das opções válidas (1, 2, 3 ou 4).")

def questao5_resp():
    x = 3
    y = 4
    a = 5
    b = 6
    if a > 0 and b > 0:
        if a != b:
            resultado = (x**2) / (a**2) + (y**2) / (b**2)
            print(f"O resultado é:{resultado}")
        else:
            print("Tente novamente: a e b devem ser diferentes.")
    else:
        print("Tente novamente: a e b devem ser positivos.")

def questao6_ex():
    print("numerador = abs(A*x1 + B*y1 + C*z1 + D)\ndenominador = math.sqrt(A**2 + B**2 + C**2)\nif ________________:\n  resultado = numerador / denominador\n  print(f\"O resultado é:{resultado}\")\nelse:\n  print(\"Tente novamente.\")")
    print("Alternativas: \n1. A != 0 or B != 0 or C != 0 \n2. A == 0 and B == 0 and C == 0 \n3. A != 0 and B != 0 and C != 0 \n4. A > 0 and B > 0 and C > 0")
    while True:
        indice = input("Digite sua resposta: ")
        if indice == '1':
           print("Resposta certa, pois pelo menos um coeficiente A, B ou C deve ser diferente de zero para fórmula válida.")
           questao6_resp()
           return True
        elif indice in ['2', '3', '4']:
           print("Resposta errada, pois a condição não garante denominador diferente de zero.")
           return False
        else:
           print("Valor inválido. Digite uma das opções válidas (1, 2, 3 ou 4).")

def questao6_resp():
    A = 1
    B = 2
    C = 3
    D = 4
    x1 = 1
    y1 = 1
    z1 = 1
    numerador = abs(A*x1 + B*y1 + C*z1 + D)
    denominador = math.sqrt(A**2 + B**2 + C**2)
    if A != 0 or B != 0 or C != 0:
        resultado = numerador / denominador
        print(f"O resultado é:{resultado}")
    else:
        print("Tente novamente.")

def questao7_ex():
    print("if _______________:\n  v = (1/3)*math.pi*h**2*(3*r - h)\n  print(f\"O volume da zona esférica é: {v}\")\nelse:\n  print(\"Não é possível calcular, pois r e h devem ser positivos.\")")
    print("Alternativas:\n1. r > 0 and h > 0\n2. r >= 0 and h > 0\n3. r > 0 and h >= 0\n4. r >= 0 and h >= 0")
    while True:
        indice = input("Digite sua resposta: ")
        if indice == '1':
            print("Resposta certa, pois r e h devem ser estritamente positivos.")
            questao7_resp()
            return True
        elif indice in ['2', '3', '4']:
            print("Resposta errada, pois r e h devem ser maiores que zero.")
            return False
        else:
            print("Valor inválido. Digite uma das opções válidas (1, 2, 3 ou 4).")

def questao7_resp():
    r = 10
    h = 4
    print(f"Com r = {r} e h = {h}:")
    v = (1/3)*math.pi*h**2*(3*r - h)
    print(f"O volume da zona esférica é: {v}")

def questao8_ex():
    print("if ____________:\n  an = a1 + (n - 1) * r\n  print(f\"O termo da P.A. é: {an}\")\nelse:\n  print(\"Não é possível calcular, pois n deve ser natural e positivo.\")")
    print("Alternativas:\n1. n > 0 and isinstance(n, int)\n2. n >= 0\n3. n > 0\n4. n >= 1")
    while True:
        indice = input("Digite sua resposta: ")
        if indice == '1':
            print("Resposta certa, pois n deve ser inteiro natural e positivo.")
            questao8_resp()
            return True
        elif indice in ['2', '3', '4']:
            print("Resposta errada, pois n deve ser inteiro e maior que zero.")
            return False
        else:
            print("Valor inválido. Digite uma das opções válidas (1, 2, 3 ou 4).")

def questao8_resp():
    a1 = 2
    r = 3
    n = 5
    print(f"Com a1 = {a1}, r = {r} e n = {n}:")
    an = a1 + (n - 1) * r
    print(f"O termo da P.A. é: {an}")

def questao9_ex():
    print("if ________________________________:\n  print(f\"a/sinA = b/sinB = c/sinC\")\nelse:\n  print(\"Não é possível aplicar a lei dos senos, pois os ângulos e lados devem ser positivos e os ângulos somar 180º.\")")
    print("Alternativas:\n1. a > 0 and b > 0 and c > 0 and (a + b + c) == 180\n2. A > 0 and B > 0 and C > 0 and (A + B + C) == 180\n3. a > 0 and b > 0 and c > 0\n4. A > 0 and B > 0 and C > 0")
    while True:
        indice = input("Digite sua resposta: ")
        if indice == '2':
            print("Resposta certa, pois os ângulos A, B e C devem ser positivos e somar 180º.")
            questao9_resp()
            return True
        elif indice in ['1', '3', '4']:
            print("Resposta errada, pois falta a condição dos ângulos somarem 180º e serem positivos.")
            return False
        else:
            print("Valor inválido. Digite uma das opções válidas (1, 2, 3 ou 4).")

def questao9_resp():
    a = 5
    b = 7
    c = 8
    A = 60
    B = 70
    C = 50
    print(f"Com ângulos A={A}°, B={B}°, C={C}° e lados a={a}, b={b}, c={c}:")
    print("Aplicando a lei dos senos: a/sinA = b/sinB = c/sinC")
    print(f"{a}/sin({A}°) = {b}/sin({B}°) = {c}/sin({C}°)")

def questao10_ex():
    print("if ________________________________:\n  c = math.sqrt(a**2 + b**2 - 2*a*b*math.cos(math.radians(C)))\n  print(f\"O lado c é: {c}\")\nelse:\n  print(\"Não é possível calcular, pois lados e ângulos devem ser positivos e respeitar as desigualdades.\")")
    print("Alternativas:\n1. a > 0 and b > 0 and c > 0 and C <= 180\n2. a < b + c and b < a + c and c < a + b and a > 0 and b > 0 and c > 0 and C <= 180\n3. a > 0 and b > 0 and C > 0 and C <= 180\n4. a > 0 and b > 0 and c > 0")
    while True:
        indice = input("Digite sua resposta: ")
        if indice == '2':
            print("Resposta certa, pois ao menos dois lados devem ser menores que a soma dos outros e os valores devem ser positivos, com ângulos ≤ 180º.")
            questao10_resp()
            return True
        elif indice in ['1', '3', '4']:
            print("Resposta errada, pois faltam condições para garantir o cálculo correto.")
            return False
        else:
            print("Valor inválido. Digite uma das opções válidas (1, 2, 3 ou 4).")

def questao10_resp():
    a = 7
    b = 10
    C = 60
    print(f"Com a = {a}, b = {b}, C = {C}°:")
    c = math.sqrt(a**2 + b**2 - 2*a*b*math.cos(math.radians(C)))
    print(f"O lado c é: {c}")
