import random

racas = ["Humano", "Elfo", "Fada"]
classes = ["Atirador", "Pugilista", "Mago"]

nome_um = ["Leandro", "Julia", "Boberto"]
nome_dois = [" dos Mares", " Junior", " Confiança Br"]

raca_heroi = random.choice(racas)
classe = random.choice(classes)
nome = f"{random.choice(nome_um)}{random.choice(nome_dois)}"

ficha_final = {
    "Nome": nome,
    "Raça": raca_heroi,
    "Classe": classe,
    "Força": random.randint(3, 18),
    "Inteligência": random.randint(3, 18),
    "Destreza": random.randint(3, 18),
    "Carisma": random.randint(3, 18)
}

print("\n--- FICHA PRONTA! ---")
print(f"Nome: {ficha_final['Nome']}")
print(f"Raça: {ficha_final['Raça']}")
print(f"Classe: {ficha_final['Classe']}")
print(f"Força {ficha_final['Força']}")
print(f"Inteligência: {ficha_final['Inteligência']}")
print(f"Destreza: {ficha_final['Destreza']}")
print(f"Carisma: {ficha_final['Carisma']}")

itens_iniciais = ["Poção de Cura", "Adaga Enferrujada", "Escudo de Madeira",
                  "Maça", "Mapa Antigo"]

mochila_heroi = []

for i in range(3):
    mochila_heroi.append(random.choice(itens_iniciais))

ficha_final = {
    "Nome": nome,
    "Raça": raca_heroi,
    "Classe": classe,
    "Força": random.randint(3, 18),
    "Inteligência": random.randint(3, 18),
    "Destreza": random.randint(3, 18),
    "Carisma": random.randint(3, 18),
    "Inventario": mochila_heroi
}

print("\n--- FICHA PRONTA! ---")
print(f"Nome: {ficha_final['Nome']}")
print(f"Raça: {ficha_final['Raça']}")
print(f"Classe: {ficha_final['Classe']}")
print(f"Força {ficha_final['Força']}")
print(f"Inteligência: {ficha_final['Inteligência']}")
print(f"Destreza: {ficha_final['Destreza']}")
print(f"Carisma: {ficha_final['Carisma']}")
print(f"Inventario: {ficha_final['Inventario']}")
