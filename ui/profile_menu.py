from ui.menu import Menu
from services.profile_service import ProfileService


class ProfileMenu(Menu):

    def __init__(self):

        self.service = ProfileService()

    def show(self):

        while True:

            self.clear()

            self.title("PERFILES SNMP")

            self.option(1, "Listar perfiles")
            self.option(2, "Ver detalle")
            self.option(0, "Volver")

            print()

            opcion = input("Seleccione una opción: ")

            if opcion == "1":

                self.list_profiles()

            elif opcion == "2":

                self.show_profile()

            elif opcion == "0":

                break

    def list_profiles(self):

        self.clear()

        self.title("PERFILES SNMP")

        perfiles = self.service.all()

        print()

        for i, p in enumerate(perfiles, start=1):

            print(f"{i}. {p.name}")

        self.pause()

    def show_profile(self):

        self.clear()

        self.title("DETALLE DEL PERFIL")

        nombre = input("Perfil: ")

        perfil = self.service.get(nombre)

        print()

        if perfil is None:

            print("Perfil no encontrado.")

            self.pause()

            return

        print("Nombre")
        print(perfil.name)
        print()

        print("Versión")
        print(perfil.version)
        print()

        print("Nivel")
        print(perfil.security_level)
        print()

        print("Usuario")
        print(perfil.username)
        print()

        print("Auth")
        print(perfil.auth_protocol)
        print()

        print("Priv")
        print(perfil.priv_protocol)

        self.pause()
