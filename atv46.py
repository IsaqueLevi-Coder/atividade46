# Sistema de Avaliação Contínua
# Permita que o usuário digite notas enquanto desejar (perguntando se quer continuar).
# Ao final, exiba a média geral e quantas notas foram informadas.
soma = 0 
contador = 0

while True:
    nota = float(input("Insira a sua nota: "))
    soma += nota
    contador += 1

    continuar = input("Continuar? sim|não: ")
    if continuar != "sim":
        break
media = soma/contador
print(f"Sua média é: {media:.2f}")
print(f"Notas informadas = {contador}")