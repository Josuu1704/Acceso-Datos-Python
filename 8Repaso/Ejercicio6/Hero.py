class Hero:
    def __init__(self, nombre, raza, poder):
        try:
            self.__valid_nombre(nombre)
            self.__valid_raza(raza)
            self.__valid_poder(poder)

            self.__nombre = nombre
            self.__raza = raza
            self.__poder = poder
            self.__inventario = []
            self.__estado = True
        except ValueError as e:
            print(e)

    @staticmethod
    def __valid_nombre(nombre):
        if not nombre:
            raise ValueError("El nombre no puede estar vacio")
        if nombre.isnumeric():
            raise ValueError("El nombre no puede ser un numero")

    @staticmethod
    def __valid_raza(raza):
        if raza.lower() not in ("humano", "elfo", "enano", "orco"):
            raise ValueError("La raza no es valida")

    @staticmethod
    def __valid_poder(poder):
        if poder < 1 or poder > 100:
            raise ValueError("No es valido")

    def setPoder(self, poder):
        self.__valid_poder(poder)
        self.__poder = poder

    def setavailable(self, available):
        self.__estado = available

    def additem(self, item):
        if not item:
            raise ValueError("El item no puede estar vacio")
        else:
           self.__inventario.append(item)

    def removeitem(self, item):
        if item in self.__inventario:
            self.__inventario.remove(item)
        else:
            raise ValueError("El objeto no esta en el inventario")

    def getinventory(self):
        return self.__inventario

    def getavailable(self):
        return self.__estado

    def getpower(self):
        return self.__poder

    def getname(self):
        return self.__nombre

    def getrace(self):
        return self.__raza


    def __str__(self):
        return f"Heroe: {self.__nombre} --- Raza: {self.__raza} --- Poder: {self.__poder} --- Objetos: {self.__inventario}"

