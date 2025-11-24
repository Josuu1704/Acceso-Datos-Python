class Pet:
    def __init__(self, name, specie, age):
        Pet.is_valid_name(name)
        Pet.is_valid_specie(specie)
        Pet.is_valid_age(age)

        self.__name = name
        self.__specie = specie
        self.__age = age
        self.__vaccinated = False

        self.__vacunar()

    @staticmethod
    def is_valid_name(name):
        if not name:
            raise ValueError("El nombre no puede estar vacío")
        if name.isnumeric():
            raise ValueError("El nombre no puede ser un número")

    @staticmethod
    def is_valid_specie(specie):
        if not specie:
            raise ValueError("La especie no puede estar vacía")

    @staticmethod
    def is_valid_age(age):
        if not isinstance(age, int):
            raise ValueError("La edad debe ser un número entero")
        if age <= 0:
            raise ValueError("La edad debe ser mayor a 0")

    @property
    def name(self):
        return self.__name

    def name(self, new_name):
        Pet.is_valid_name(new_name)
        self.__name = new_name

    @property
    def age(self):
        return self.__age

    def age(self, new_age):
        Pet.is_valid_age(new_age)
        self.__age = new_age

    def __vacunar(self):
        self.__vacunada = True

    def mostrar_vacunacion(self):
        return self.__vacunada

    def __str__(self):
        estado = "Vacunada" if self.__vacunada else "No vacunada"
        return f"Mascota: {self.__name}, Especie: {self.__specie}, Edad: {self.__age}, Estado: {estado}"
