

class User:
    def __init__(self, username, email, age, activate = True):
        try:
            self.valid_username(username)
            self.valid_email(email)
            self.valid_age(age)

            self.__username = username
            self.__email = email
            self.__age = age
            self.__activate = activate
        except ValueError as e:
            print(e)

    @staticmethod
    def valid_username(username):
        if not username:
            raise ValueError("El nombre no puede estar vacío")
        if username != username.strip():
            raise ValueError("El nombre no puede contener espacios")
        if username.isnumeric():
            raise ValueError("El nombre no puede ser numérico")

    @staticmethod
    def valid_email(email):
        if "@" not in email or "." not in email:
            raise ValueError("Email invalido")

    @staticmethod
    def valid_age(age):
        if age < 14 or age > 120:
            raise ValueError("La edad tiene que estar entre 14 y 120")

    def setEmail(self,email):
        self.__email =email

    def setAge(self, age):
        self.__age = age

    def activate(self):
        self.__activate =True

    def desactivate(self):
        self.__activate =False

    def isActive(self):
        return self.__activate

    def __str__(self):
        if self.__activate:
            return f"User: {self.__username} ({self.__age} años) -- Activo"
        else:
            return f"User: {self.__username} ({self.__age} años) -- Inactivo"

class Activity:
    def __init__(self, user, type, duration):
        try:
            self.__valid_user(user)
            self.__valid_type(type)
            self.__valid_duration(duration)

            self.__user = user
            self.__type = type
            self.__duration = duration
        except ValueError as e:
            print(e)

    @staticmethod
    def __valid_user(user):
        if not isinstance(user, User):
            raise ValueError("Usuario invalido")
        return user

    @staticmethod
    def __valid_type(type):
        if type not in ("login", "compra", "comentario", "visita"):
            raise ValueError("El type debe ser login, compra, comentario, visita")

    @staticmethod
    def __valid_duration(duration):
        if duration < 0:
            raise ValueError ("La duración debe ser mayor a 0")

    def setDuration(self, duration):
        self.__duration = duration

    def getDuration(self):
        return self.__duration

    def __str__(self):
        return f"Actividad: {self.__type} -- Usuario: {self.__user} -- Duración: {self.__duration} min"
