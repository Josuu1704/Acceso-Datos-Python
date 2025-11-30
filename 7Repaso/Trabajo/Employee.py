class Employee:
    def __init__(self, nombre, horas,precio):
        self.__valid_nombre(nombre)
        self.__valid_horas(horas)
        self.__valid_precio(precio)

        self.__nombre = nombre
        self.__horas = horas
        self.__precio = precio

    @staticmethod
    def __valid_nombre(nombre):
        if nombre.isnumeric():
            raise ValueError("El nombre no puede ser un numero")
        if not nombre:
            raise ValueError("El nombre n o puede star vacio")

    @staticmethod
    def __valid_horas(horas):
        if horas < 1:
            raise ValueError("La hora tiene que ser entre 1 y 200")
        if horas > 200:
            raise ValueError("La hora tiene que ser entre 1 y 200")

    @staticmethod
    def __valid_precio(precio):
        if precio <= 5:
            raise ValueError("El precio debe ser mayor a 5")

    @property
    def horas(self):
        return self.__horas

    @horas.setter
    def horas(self, nueva_hora):
        self.__valid_horas(nueva_hora)
        self.__horas = nueva_hora

    def __str__(self):
        return f"Nombre: {self.__nombre}"
