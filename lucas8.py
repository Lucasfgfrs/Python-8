import random
import os

# Nome do arquivo de placar
arquivo_placar = "placar.txt"

# Garantir que o arquivo exista
if not os.path.exists(arquivo_placar):
    with open(arquivo_placar, "w") as arquivo:
        arquivo.write("")

# Pegar o nome do jogador
nome = input("Digite seu nome: ")

# Gerar número aleatório de 1 a 20
numero_secreto = random.randint(1, 100)
tentativas = 0

print("Tente adivinhar o número entre 1 e 20!")

# Loop do jogo
while True:
    palpite = int(input("Seu palpite: "))
    tentativas += 1

    if palpite < numero_secreto:
        print("Muito baixo! Tente um número maior.")
    elif palpite > numero_secreto:
        print("Muito alto! Tente um número menor.")
    else:
        print(f"\n🎉 Parabéns, {nome}! Você acertou em {tentativas} tentativas.")
        break

# ====== Atualizar o placar ======
# Ler placares anteriores
placares = []

with open(arquivo_placar, "r") as arquivo:
    for linha in arquivo:
        if ":" in linha:
            jogador, tent = linha.strip().split(":")
            placares.append((jogador.strip(), int(tent.strip().split()[0])))

# Adicionar o novo jogador
placares.append((nome, tentativas))

# Ordenar do menor número de tentativas (melhor jogador) para o maior
placares.sort(key=lambda x: x[1])

# Manter só o top 10
placares = placares[:10]

# Salvar o novo ranking no arquivo
with open(arquivo_placar, "w") as arquivo:
    for jogador, tent in placares:
        arquivo.write(f"{jogador}: {tent} tentativas\n")

# Mostrar o ranking atualizado
print("\n🏆 === TOP 10 JOGADORES === 🏆")
for i, (jogador, tent) in enumerate(placares, start=1):
    print(f"{i}º - {jogador}: {tent} tentativas")