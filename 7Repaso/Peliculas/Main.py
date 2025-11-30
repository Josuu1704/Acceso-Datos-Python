from Movie import Movie
lista = []

salir = False

while not salir:
    print("1. Introduce una pelicula\n2. Muestra las peliculas\n3.Peliculas con o mas de 7\n4.Salir")
    opt = int(input("Introduce una opcion: "))

    try:
        if opt == 1:
            titulo = input("Introduce el titulo de la pelicula: ")
            genero = input("Introduce el genero de la pelicula: ")
            puntuacion = float(input("Introduce la puntuacion de la pelicula: "))
            pelicula = Movie(titulo, genero, puntuacion)
            lista.append(pelicula)
        elif opt == 2:
            if not lista:
                print("No hay peliculas registradas")
            else:
                for pelicula in lista:
                    print(pelicula)
        elif opt == 3:
            peliculas_puntacion_7 = list(filter(lambda pel: pel.puntuacion >= 7, lista))
            for pelicula in peliculas_puntacion_7:
                print(pelicula)

    except ValueError as e:
        print("[ERRO]", e, sep="->")
