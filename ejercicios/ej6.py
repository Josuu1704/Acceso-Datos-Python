"""
Crea un programa en Python que permita gestionar una lista de tareas pendientes utilizando
funciones y manejo de excepciones. El programa debe almacenar las tareas en una lista llamada
tasks, donde cada elemento será una cadena de texto. Se deben crear funciones para añadir,
eliminar y mostrar tareas. La función add_task(task: str, task_list: list[str]) debe añadir una
tarea a la lista, pero antes debe comprobar que el texto no esté vacío y que no sea numérico; en
caso de incumplir estas condiciones, deberá lanzar una excepción ValueError con un mensaje adecuado.
La función remove_task(task: str, task_list: list[str]) debe eliminar la tarea indicada si existe,
y lanzar un ValueError si el elemento no se encuentra en la lista. La función show_tasks(task_list: list[str])
debe mostrar todas las tareas numeradas, y si la lista está vacía, debe lanzar un ValueError indicando
que no hay tareas registradas.

En el programa principal debe implementarse un menú en bucle que permita al usuario elegir entre cuatro opciones:
    - 1. Añadir una nueva tarea,
    - 2. Eliminar una tarea existente.
    - 3. Mostrar la lista completa de tareas.
    - 4. Salir del programa.

Cada opción debe ejecutarse dentro de un bloque try/except (Si se requiere) para capturar y mostrar
los mensajes de error sin que el programa se detenga. Los mensajes deben ser claros, mostrando
confirmaciones cuando una acción se realice correctamente y avisos cuando ocurra algún error
(por ejemplo, si el usuario intenta eliminar una tarea inexistente o introduce un valor no válido).
El programa debe continuar ejecutándose hasta que el usuario elija la opción de salir.
"""

list_tasks = []


def add_task(task: str):
    if len(task) == 0:
        raise ValueError("La tarea no puede estar vacía")
    if task in list_tasks:
        raise ValueError(f"La tarea {task} ya existe")
    if task.isnumeric():
        raise ValueError(f"La tarea no puede ser un número.")
    print("Tarea añadida correctamente.\n")
    list_tasks.append(task)


def remove_task(task: str):
    if task not in list_tasks:
        raise ValueError("La tarea no se encuentra en la lista.")
    list_tasks.remove(task)


def show_tasks():
    print("[")
    for i in range(len(list_tasks)):
        print(f"\t{1}. {list_tasks[i]}")
    print("]")
    print("\n")


def list_menu():
    val = True
    while val:
        print("Introduce una opción: ")
        print("1. Añadir tarea")
        print("2. Eliminar tarea")
        print("3. Mostrar tarea")
        print("4. Salir")
        opt = int(input(">> "))
        try:
            if opt == 1:
                task = input("Introduce una tarea a la lista: ")
                add_task(task)
            elif opt == 2:
                if len(list_tasks) == 0:
                    print("No hay tareas registradas")
                else:
                    print("\n")
                    show_tasks()
                    task_remove = input("Introduce una tarea para borrar: ")
                    remove_task(task_remove)
            elif opt == 3:
                show_tasks()
            elif opt == 4:
                val = False

        except ValueError as e:
            print(e)
            print("\n")


list_menu()
