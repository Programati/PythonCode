import os
from abc import ABC, abstractmethod

os.system("cls")


class GrupoBase(ABC):
    @abstractmethod
    def agregar_nombres(self, *args):
        pass

    @abstractmethod
    def obtener_nombres(self):
        pass

    def __str__(self):
        nombres_listados = "\n".join(self.obtener_nombres())
        return f"Hay {len(self.obtener_nombres())} personas en el grupo.\n{nombres_listados}"


class Grupo(GrupoBase):
    # class Grupo:
    def __init__(self, *args):
        self._nombres = list(args)

    def agregar_nombres(self, *args):
        self._nombres.extend(args)

    def obtener_nombres(self):
        return sorted(self._nombres)

    # def __str__(self):
    #     nombres_listados = "\n".join(self.obtener_nombres())
    #     return f"Hay {len(self._nombres)} personas en el grupo.\n{nombres_listados}"


class GrupoSinRepetir(GrupoBase):
    # class GrupoSinRepetir:
    def __init__(self, *args):
        self._nombres = set(args)

    def agregar_nombres(self, *args):
        self._nombres.update(args)

    def obtener_nombres(self):
        return sorted(self._nombres)

    # def __str__(self):
    #     nombres_listados = "\n".join(self.obtener_nombres())
    #     return f"Hay {len(self._nombres)} personas en el grupo.\n{nombres_listados}"


class System(GrupoSinRepetir):
    def __init__(self, *args):
        super().__init__(*args)

    def menu(self):
        while True:
            opcion = input(
                "Seleccione una opcion:\n1-Ingresar nombre\n2-Listar nombres\n3-Salir!\n"
            )
            if opcion == "1":
                nombre = input("Nombre: ")
                self.agregar_nombres(nombre)
                continue
            elif opcion == "2":
                print(super().__str__())
                continue
            elif opcion == "3":
                print("Saliendo ...")
                break
            else:
                print("Opcion incorrecta!")
                continue


if __name__ == "__main__":
    app = System()
    app.menu()
