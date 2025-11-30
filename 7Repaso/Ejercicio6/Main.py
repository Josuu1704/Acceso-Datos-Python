from functools import reduce
from User import User,Activity

usuarios = []

try:
    userInvalido1 = User("", "usuario@gmail.com", 17) #Nombre Vacio
    userInvalido2 = User(" hola", "usuario@gmail.com", 17) #Nombre con espacios
    userInvalido3 = User("43", "usuario@gmail.com", 17) #Nombre con numero
    userInvalido4 = User("Josue", "usuariogmail.com", 17) #Email sin @
    userInvalido5 = User("Jaime", "usuario@gmailcom", 17) #Email sin .
    userInvalido6 = User("Jaime", "usuario@gmail.com", 2) #Edad invalida

    Josue = User("Josue", "josue@gmail.com", 21)
    Jaime = User("Jaime", "Jaime@gmail.com", 21)
    Celia = User("Celia", "celia@gmail.com", 21)
    Sam = User("Sam", "sam@gmail.com", 21)
    Josue.desactivate()
    print("Josue desactivado")
    usuarios.append(Josue)
    usuarios.append(Jaime)
    usuarios.append(Celia)
    usuarios.append(Sam)
    print("")
    for usuario in usuarios:
        print(usuario)
    print("")

except ValueError as e:
    print("[ERROR]", e ,sep="->")

actividades = []
try:
    actInvalida1 = Activity("Rodrigo", "login", 23)
    actInvalida2 = Activity(userInvalido1, "venta", 23)
    actInvalida1 = Activity(userInvalido2, "login", -23)

    act1 = Activity(Sam, "login", 54)
    act2 = Activity(Jaime, "login", 54)
    act3 = Activity(Celia, "login", 54)

    actividades.append(act1)
    actividades.append(act2)
    actividades.append(act3)
    print("")
    for actividad in actividades:
        print(actividad)
    print("")

except ValueError as e:
    print("[ERROR]", e,sep="->")

usuarios_activos = list(filter(lambda usr: usr.isActive(), usuarios))
print("Activos: ")
for activos in usuarios_activos:
    print(f"\t{activos}")
print("")

duracion_actividad = list(map(lambda usr: usr.getDuration(), actividades))
print("Duracion: ")
for duracion in duracion_actividad:
    print(f"\t{duracion}")
print("")

minutos_total = reduce(lambda cont, act:cont + act.getDuration(),actividades, 0)
print(f"Total: {minutos_total}")
