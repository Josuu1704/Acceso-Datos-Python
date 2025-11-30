from Hero import Hero
from functools import reduce
heroes = []
try:
    alex = Hero("Alex", "humano", 40)
    stephano = Hero("Stephano", "orco", 80)
    fabio = Hero("Fabio", "enano", 70)
    elfo_elite = Hero("Elfo Supremo", "elfo", 100)

    alex.additem("Lira")
    alex.additem("Armadura Ligera")
    stephano.additem("Maza")
    stephano.additem("Armadura Pesada")
    stephano.additem("Falda de Princesa")
    stephano.removeitem("Falda de Princesa")
    fabio.additem("Martillo Mágico")
    fabio.additem("Yunque")
except ValueError as e:
    print(e)

heroes.append(alex)
heroes.append(stephano)
heroes.append(fabio)
heroes.append(elfo_elite)

missions = [
    {
        "title": "Defender la Fortaleza",
        "difficulty": 40,
        "required_items": ["Maza"],
        "reward": 10
    },
    {
        "title": "Derrotar al Dragón Milenario",
        "difficulty": 50,
        "required_items": ["Espada Sagrada"],
        "reward": 15
    },
    {
        "title": "Entretener al Público",
        "difficulty": 20,
        "required_items": ["Lira"],
        "reward": 5
    }
]

def assign_mission(hero: Hero, mission):
    try:
        hasobjects = True
        if not hero.getavailable():
            raise ValueError(f"{hero.getname()} falló '{mission['title']}': El héroe no está disponible")
        for object in mission['required_items']:
            if object not in hero.getinventory():
                raise ValueError(f"{hero.getname()} falló '{mission['title']}': Faltan objetos requeridos")
        if hero.getpower() < mission['difficulty']:
            raise ValueError(f"{hero.getname()} falló '{mission['title']}': Poder insuficiente")
        hero.setPoder(mission['reward'])
        hero.setavailable(False)
        print(f"{hero.getname()} completó la misión '{mission['title']}' y obtuvo +{mission['reward']} de poder.")
    except ValueError as e:
        print(e)

elite_elves = list(filter(lambda hero: hero.getrace() == "elfo" and hero.getpower() >= 60, heroes))
available_names = list(map(lambda hero: hero.getname() if hero.getavailable() == True else None, heroes))
podertotal = reduce(lambda cont, hero: hero.getpower() + cont, heroes, 0)

print("=== REGISTRO DE ELDORIA ===\n")
print("Héroes creados:")
for hero in heroes:
    print(f"- {hero}")
print("\n")

print("Intentando asignar misiones...")
assign_mission(alex, missions[2])
assign_mission(fabio, missions[1])
assign_mission(alex, missions[0])
assign_mission(stephano, missions[0])

print("\n")

print(f"Héroes élite:")
for elfo in elite_elves:
    print(f"- {elfo}")
print("\n")
print(f"Poder total de los héroes activos: {podertotal}")
