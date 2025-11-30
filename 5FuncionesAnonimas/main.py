"""
lambda [parametros]: [expresion]
    - lambda -> Equivale a la forma de inicializar una función anónima.
    - parametros -> 1 ... n, equivalen a los parámetros con los que trabajaremos en la fn
    - expresión -> Es la operación que retorna un valor al finalizar el proceso.

Características:
    - No usa return (No ponemos return, esta expresión ya considera esta operación)
    - Todo se hace en una misma expresión.
    - No puede tener múltiples líneas.
    - No puede tener lógica compleja.

"""
from functools import reduce


def sumar(a, b):
    return a + b


def ot_sumar(a, b):
    if a > 5:
        return a
    else:
        return a + b


suma_anonima = lambda a, b: a + b

suma_total = sumar(1, 2)
print(suma_total)

5 + suma_anonima(4, 5)
print(5 + suma_anonima(4, 5))

textos = lambda txt1, txt2: txt1 + txt2
print(textos("hola", "mundo"))

otra_suma = lambda a, b: a if a > 5 else a + b
print(otra_suma(1, 2))
print(otra_suma(10, 2))

print("\n#################")
print("#################")
print("#################\n")

array = [("Juan", 0), ("Camilo", 5), ("Pepe", 2)]
arr_1_ordenado = sorted(array, key=lambda n: n[1])
arr_1_ordenado_nombre = sorted(array, key=lambda n: n[0], reverse=True)
print(arr_1_ordenado)
print(arr_1_ordenado_nombre)

print("\n#################")
print("#################")
print("#################\n")

empleados = [
    {"nombre": "Admin", "nota": 5, "salario": 50000},
    {"nombre": "John", "nota": 3, "salario": 60000},
    {"nombre": "Pepe", "nota": 0, "salario": 10000}
]
ord_salario = sorted(empleados, key=lambda emp: emp["salario"])
ord_nota = sorted(empleados, key=lambda emp: emp["nota"])
print(ord_salario)
print(ord_nota)

print("\n#################")
print("#################")
print("#################\n")

"""
Crear una función normal que ordene los siguientes valores en base a valoraciones:
    - Función normal que ordene este array.
    - Suma las dos primeras valoraciones con lambda.
    - Ordena este array haciendo uso de sorted.
"""


def ordenar(rev):
    valoraciones = []
    for i in range(len(rev)):
        aux = 0
        for item in rev:
            if item["valoracion"] > aux and item not in valoraciones:
                aux = item["valoracion"]
                aniadir = item
        valoraciones.append(aniadir)
    print(valoraciones)


reviews = [
    {"nombre": "Pelicula 1", "valoracion": 3.4},
    {"nombre": "Pelicula 2", "valoracion": 4.2},
    {"nombre": "Pelicula 3", "valoracion": 4.4},
    {"nombre": "Pelicula 4", "valoracion": 3.7},
]
ordenar(reviews)

suma_valoraciones = lambda v1, v2: v1 + v2
suma_valoraciones_otra_forma = lambda r: r[0]["valoracion"] + r[1]["valoracion"]
print(suma_valoraciones(reviews[0]["valoracion"], reviews[1]["valoracion"]))
print(suma_valoraciones_otra_forma(reviews))

ord_array_valoraciones = sorted(reviews, key=lambda rv: rv["valoracion"], reverse=True)
print(ord_array_valoraciones)


print("\n#################")
print("####### MAP #########")
print("#################\n")

empleados = [
    {"nombre": "Admin", "nota": 5, "salario": 50000, "departamento": "IT"},
    {"nombre": "John", "nota": 3, "salario": 60000, "departamento": "RRHH"},
    {"nombre": "Pepe", "nota": 0, "salario": 10000, "departamento": "IT"}
]
empleados_salario_x2 = list(map(lambda emp: emp["salario"] * 2, empleados))
print(empleados_salario_x2)

print("\n#################")
print("####### FILTER #########")
print("#################\n")

empleados_salario_50000 = list(filter(lambda emp: emp["salario"] >= 50000, empleados))
print(empleados_salario_50000)
solo_IT = list(filter(lambda emp: emp["departamento"] == "IT", empleados))
print(solo_IT)

print("\n#################")
print("####### REDUCE #########")
print("#################\n")
def suma_todo_salarios():
    cont = 0
    for emp in empleados:
        cont += emp["salario"]
    return cont

suma_salarios = reduce(lambda cont, emp: cont + emp["salario"], empleados, 0)
suma_salarios_IT = reduce(lambda cont, emp: cont + emp["salario"] if emp["departaento"] == "IT" else cont, empleados, 0)
print(suma_salarios)
print(suma_salarios_IT)