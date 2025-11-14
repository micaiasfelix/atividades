import random

tipo_monstros = ["Zumbi", "Vampiro", "Mumia", "Vovó Baya"]

locais_encontro = ["Deserto", "Cidade Abandonada", "Antiga Rua Sete", " Beco"]

tipo_monstros = random.choice(tipo_monstros)
local_escolhido = random.choice(locais_encontro)

monstro_dict = {
    "Tipo": tipo_monstros,
    "Local de Encontro": local_escolhido,
    "Vida": random.randint(10, 50),
    "Força": random.randint(1, 8),
}

print("\n--- FICHA PRONTA! ---")
print(f"Tipo: {monstro_dict['Tipo']}")
print(f"Local de Encontro: {monstro_dict['Local de Encontro']}")
print(f"Vida: {monstro_dict['Vida']}")
print(f"Força: {monstro_dict['Força']}")
