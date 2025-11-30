class Movie:
    def __init__(self, titulo, genero, puntuacion):
        self.__valid_titulo(titulo)
        self.__valid_genero(genero)
        self.__valid_puntuacion(puntuacion)

        self.__titulo = titulo
        self.__genero = genero
        self.__puntuacion = puntuacion

    @staticmethod
    def __valid_titulo(titulo):
        if not titulo:
            raise ValueError("El titulo no puede estar vacío")

    @staticmethod
    def __valid_genero(genero):
        generos_validos = ["accion", "comedia", "drama", "terror"]
        if genero not in generos_validos:
            raise ValueError("El genero solo puede ser acción, comedia, drama o terror")
        if genero.isnumeric():
            raise ValueError("El genero no puede ser un número")

    @staticmethod
    def __valid_puntuacion(puntuacion):
        if puntuacion < 0:
            raise ValueError("La puntuacion tiene que ser entre el 0 o 10 ")
        if puntuacion > 10:
            raise ValueError("La puntuacion tiene que ser entre el 0 o 10 ")


    @property
    def titulo(self):
        return self.__titulo

    @property
    def genero(self):
        return self.__genero

    @property
    def puntuacion(self):
        return self.__puntuacion

    def __str__(self):
        return f"Nombre: {self.__titulo}\nGenero: {self.__genero}\nPuntuacion: {self.__puntuacion}"
