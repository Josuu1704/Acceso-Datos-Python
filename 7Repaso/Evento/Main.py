from Participant import Participant

Participantes = []
salir = False

while not salir:
    print("1. Introducir participante\n2.Mostrar Participantes\n3.Marcar como pagado\n4. Cancelar pago\n5. Salir")
    opt = int(input("Selecciona una opcion: "))

    try:
        if opt == 1:
            nombre = input("Introduce el nombre del participante: ")
            email = input("Introduce el email del participante")
            participante = Participant(nombre, email)
            Participantes.append(participante)
        elif opt == 2:
            if not Participantes:
                print("No hay participantes")
            else:
                for participante in Participantes:
                    print(participante)
        elif opt == 3:
            if not Participantes:
                print("No hay participantes registrados")
            else:
                buscar = input("Introduce el participante que ha pagado: ")
                for participante in Participantes:
                    if participante.nombre == buscar:
                        participante.pay()
                        print("Pago registrado: ", participante)
        elif opt == 4:
            if not Participantes:
                print("No hay participantes registrados")
            else:
                buscar = input("Introduce el participante para revertir el pago: ")
                for participante in Participantes:
                    if participante.nombre == buscar:
                        participante.cancel()
                        print("Pago registrado: ", participante)

        elif opt == 5:
            salir = True
            print("saliendo del programa")
        else:
            print("Opcion no valida")

    except ValueError as e:
        print("[ERROR]", e, sep=" -> ")
