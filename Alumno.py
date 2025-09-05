import os

from Persona import Persona

os.system("cls")


class Alumno(Persona):
    def __init__(self, dni, nombre, apellido, anio, lu=100, comision=0):
        super().__init__(dni, nombre, apellido, anio)
        self.lu = lu
        self.comision = comision

    @property
    def lu(self):
        return self._lu

    @property
    def comision(self):
        return self._comision

    @lu.setter
    def lu(self, lu):
        if (isinstance(lu, int) or str(lu).isdigit()) and int(lu) > 0:
            self._lu = lu
        else:
            self._lu = 123456

    @comision.setter
    def comision(self, comision):
        if (isinstance(comision, int) or str(comision).isdigit()) and (
            int(comision) > 0 and int(comision) <= 10
        ):
            self._comision = comision
        else:
            self._comision = "0"

    def __str__(self):
        return f"{super().__str__()} \nN° Libreta: {self.lu}\nComisión: {self.comision}\nNombre del archivo: {__name__}"


if __name__ == "__main__":
    persona = Persona(45178960, "Franco Daniel", "Colapinto", 2001)
    alumno = Alumno(35682527, "Matias Jose", "Martinez", 1994, 5151, 6)
    print("Datos del Alumno".center(50, "-"))
    print(alumno)
    alumno = Alumno(
        persona.dni, persona.nombre, persona.apellido, persona.anio, 47893, 3
    )
    print("Datos del Alumno".center(50, "-"))
    print(alumno)
    print(f"Ejecutando en el archivo: {__name__}")
