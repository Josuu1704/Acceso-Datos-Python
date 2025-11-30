nombres = []

salir = False

while not salir:
        nombre = input("Nombre -> ")
        if nombre == "salir":
            salir = True
            print("Saliendo del programa")
        else:
            nombres.append(nombre)

if len(nombres) == 0:
    print("No se han introducido nombres")
else:
    print(f"Se han introducido {len(nombres)} nombres")
    nombres.sort()
    print(nombres)
