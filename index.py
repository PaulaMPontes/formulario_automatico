import math
from funcoes import *

acertos = 0
erros = 0

questoes = [
    questao1_ex,
    questao2_ex,
    questao3_ex,
    questao4_ex,
    questao5_ex,
    questao6_ex,
    questao7_ex,
    questao8_ex,
    questao9_ex,
    questao10_ex
]

print("--- Questionário sobre Fórmulas Matemáticas ---\n"
     "• Responda as questões;\n"
     " OBS: As respostas não podem ser alteradas após inseridas;")

for i, func in enumerate(questoes, 1):
    print(f"\nQuestão {i}:")
    if func():
        acertos += 1
    else:
        erros += 1

print(f"\n--- RESULTADO ---\nAcertos: {acertos}\nErros: {erros}")
