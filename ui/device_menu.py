import asyncio

from ui.menu import Menu
from services.device_service import DeviceService


class DeviceMenu(Menu):

    def __init__(self):

        self.service = DeviceService()

    def show(self):

        while True:

            self.clear()

            self.title("ADMINISTRACIÓN DE DISPOSITIVOS")

            self.option(1, "Listar dispositivos")
            self.option(2, "Agregar dispositivo")
            self.option(3, "Editar dispositivo")
            self.option(4, "Eliminar dispositivo")
            self.option(5, "Probar conexión SNMP")
            self.option(0, "Volver")

            print()

            opcion = input("Seleccione una opción: ")

            if opcion == "1":

                self.list_devices()

            elif opcion == "2":

                self.add_device()

            elif opcion == "3":

                self.edit_device()

            elif opcion == "4":

                self.delete_device()

            elif opcion == "5":

                asyncio.run(self.test_connection())

            elif opcion == "0":

                break

    def list_devices(self):

        self.clear()

        self.title("DISPOSITIVOS")

        for device in self.service.manager.all():

            print(f"Nombre  : {device.name}")
            print(f"IP      : {device.ip}")
            print(f"Usuario : {device.username}")
            print(f"Puerto  : {device.port}")

            self.line()

        self.pause()

    def add_device(self):

        self.clear()

        self.title("AGREGAR DISPOSITIVO")

        name = input("Nombre                : ")
        ip = input("IP                    : ")
        username = input("Usuario SNMP          : ")
        auth_password = input("Auth Password         : ")
        priv_password = input("Priv Password         : ")
        auth_protocol = input("Auth Protocol (MD5/SHA): ").upper()
        priv_protocol = input("Priv Protocol (DES/AES): ").upper()

        port = input("Puerto [161]          : ")

        if port == "":
            port = 161

        ok, mensaje = self.service.add_device(
            name,
            ip,
            username,
            auth_password,
            priv_password,
            auth_protocol,
            priv_protocol,
            port,
        )

        print()
        print(mensaje)

        self.pause()

    def edit_device(self):

        self.clear()

        self.title("EDITAR DISPOSITIVO")

        current = input("Dispositivo a editar: ")

        device = self.service.manager.get(current)

        if device is None:

            print()
            print("Dispositivo no encontrado.")
            self.pause()

            return

        print()
        print("Presione ENTER para conservar el valor actual.")
        print()

        name = input(f"Nombre [{device.name}]: ")
        ip = input(f"IP [{device.ip}]: ")
        username = input(f"Usuario [{device.username}]: ")
        auth = input("Auth Password: ")
        priv = input("Priv Password: ")
        auth_protocol = input(f"Auth ({device.auth_protocol}): ")
        priv_protocol = input(f"Priv ({device.priv_protocol}): ")
        port = input(f"Puerto [{device.port}]: ")

        ok, mensaje = self.service.update_device(
            current,
            name,
            ip,
            username,
            auth,
            priv,
            auth_protocol,
            priv_protocol,
            port,
        )

        print()
        print(mensaje)

        self.pause()

    def delete_device(self):

        self.clear()

        self.title("ELIMINAR DISPOSITIVO")

        name = input("Nombre del dispositivo: ")

        print()

        confirmar = input("¿Está seguro? (S/N): ").upper()

        if confirmar != "S":

            return

        ok, mensaje = self.service.delete_device(name)

        print()
        print(mensaje)

        self.pause()

    async def test_connection(self):

        self.clear()

        self.title("PROBAR CONEXIÓN SNMP")

        name = input("Nombre del dispositivo: ")

        print()
        print("Probando conexión...")
        print()

        ok, mensaje = await self.service.test_connection(name)

        if ok:

            print("✓ Conexión exitosa")
            print()
            print(mensaje)

        else:

            print("✗ Error")
            print()
            print(mensaje)

        self.pause()
