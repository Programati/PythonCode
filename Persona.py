import os
from datetime import datetime  # , timedelta

os.system("cls")


class Persona:
    """Clase Persona
    DNI - Nombre - Apellido - Año de Nacimiento
    """

    def __init__(self, dni=0, nombre="DefaultN", apellido="DefaultA", anio=1930):
        """
        DNI - Nombre - Apellido - Año De Nacimiento
        """
        self.dni = dni
        self.nombre = nombre
        self.apellido = apellido
        self.anio = anio

    @property
    def dni(self):
        return self._dni

    @property
    def nombre(self):
        return self._nombre

    @property
    def apellido(self):
        return self._apellido

    @property
    def anio(self):
        return self._anio

    @dni.setter
    def dni(self, dni):
        if (isinstance(dni, int) or str(dni).isdigit()) and (
            int(dni) > 0 and int(dni) < 100000000
        ):
            self._dni = dni
        else:
            self._dni = 0

    @nombre.setter
    def nombre(self, nombre):
        if isinstance(nombre, str) and len(nombre) > 3 and not str(nombre).isdigit():
            self._nombre = nombre
        else:
            self._nombre = "DefaultN"

    @apellido.setter
    def apellido(self, apellido):
        if (
            isinstance(apellido, str)
            and len(apellido) > 3
            and not str(apellido).isdigit()
        ):
            self._apellido = apellido
        else:
            self._apellido = "DefaultA"

    @anio.setter
    def anio(self, anio):
        fecha_hoy = datetime.now()
        if (isinstance(anio, int) or str(anio).isdigit()) and (
            int(anio) > 1929 and int(anio) < fecha_hoy.year
        ):
            self._anio = int(anio)
        else:
            self._anio = 1930

    def calcular_edad(self):
        fecha_hoy = datetime.now()
        edad = fecha_hoy.year - self.anio
        return edad

    def __str__(self):
        return f"Apellido y Nombre: {self.apellido}, {self.nombre}\nDNI:{self.dni} \nEdad: {self.calcular_edad()}\nNombre del archivo: {__name__}"


if __name__ == "__main__":
    persona = Persona(35682527, "Matias Jose", "Martinez", 1994)
    print(persona)
    print("Estamos ejecutando el código en el archivo")
    print(__name__)
