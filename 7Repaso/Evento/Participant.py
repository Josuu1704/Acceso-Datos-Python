class Participant:
    def __init__(self, nombre, email):
        self.__valid_nombre(nombre)
        self.__valid_email(email)

        self.__nombre = nombre
        self.__email = email
        self.__pagado = False

    @staticmethod
    def __valid_nombre(nombre):
        if not nombre:
            raise ValueError ("El nombre no puede estar vacio")
        if nombre.isnumeric():
            raise ValueError("EL nombre no puede ser un numero")

    @staticmethod
    def __valid_email(email):
        if "@" not in email:
            raise ValueError ("El email no es valido")


    @property
    def email(self):
        return self.__email

    @property
    def nombre(self):
        return self.__nombre

    @email.setter
    def email(self, nuevo_email):
        self.__valid_email(nuevo_email)
        self.__email = nuevo_email

    def pay(self):
        self.__pagado = True

    def cancel(self):
        self.__pagado = False

    def __str__(self):
        if self.__pagado:
            estado = "Pagado"
        else:
            estado = "No pagado"

        return f"Nombre: {self.__nombre}, Email: {self.__email}, Estado: {estado}"
