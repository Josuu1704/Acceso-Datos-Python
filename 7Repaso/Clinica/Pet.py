class Pet:
    def __init__(self,nombre,especie,edad):
        self.__nombre = nombre
        self.__especie = especie
        self.__edad = edad

    @staticmethod
    def __valid_nombre(nombre):
        if not nombre:
            raise ValueError("El nombre no puede estar vacio")
        if nombre.isnumeric():
            raise ValueError("El nombre no puede ser un numero")

    @staticmethod
    def __valid_especie(especie):
        if especie.isnumeric():
            raise ValueError("La especie tiene que ser un String")
        if not especie:
            raise ValueError("La especie no puede estar vacio")

    @staticmethod
    def __valid_edad(edad):
        if edad < 0:
            raise ValueError("La edad tiene que ser mayor a 0")

    def __vacunar(self):
        self.__vacunada = True

    def __str__(self):
        return f"{self.__nombre} -> {self.__edad} años -> {self.__especie} -> Vacunada: {self.__vacunada}"
