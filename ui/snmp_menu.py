import asyncio

from ui.menu import Menu
from services.snmp_service import SNMPService
from services.profile_service import ProfileService

class SNMPMenu(Menu):

    def __init__(self):

        self.service = SNMPService()
        
        self.profile_service = ProfileService()

    def show(self):

        while True:

            self.clear()

            self.title("CONSULTAS SNMP")

            self.option(1, "GET")
            self.option(2, "GETNEXT")
            self.option(3, "WALK")
            self.option(4, "GETBULK")
            self.option(5, "SET")
            self.option(6, "Explorador MIB")
            self.option(0, "Volver")

            print()

            opcion = input("Seleccione una opción: ")

            if opcion == "1":

                asyncio.run(self.get())

            elif opcion == "2":

                asyncio.run(self.get_next())

            elif opcion == "3":

                asyncio.run(self.walk())

            elif opcion == "4":

                asyncio.run(self.get_bulk())

            elif opcion == "5":

                asyncio.run(self.set())

            elif opcion == "6":

                self.search()

            elif opcion == "0":

                break

    async def get(self):

        self.clear()

        self.title("SNMP GET")

        device = input("Dispositivo: ")

        profile = self.select_profile(device)

        if profile is False:

            return

        print()

        oid = input("OID u objeto MIB: ")

        print()
        print("Consultando...")

        respuesta = await self.service.get(
            device,
            oid,
            profile,
        )

        print()

        if respuesta.success:

            print("Consulta exitosa")
            print()

            print("OID")
            print(respuesta.oid)

            print()

            print("Tipo")
            print(respuesta.data_type)

            print()

            print("Valor")
            print(respuesta.value)

        else:

            print("Error")
            print()

            print(respuesta.error)

        self.pause()

    async def get_next(self):

        self.clear()

        self.title("SNMP GETNEXT")

        device = input("Dispositivo: ")

        profile = self.select_profile(device)

        if profile is False:

            return

        print()

        oid = input("OID u objeto MIB: ")

        print()
        print("Consultando...")

        respuesta = await self.service.get_next(
            device,
            oid,
            profile,
        )

        print()

        if respuesta.success:

            print("Consulta exitosa")
            print()

            print("OID")
            print(respuesta.oid)

            print()

            print("Tipo")
            print(respuesta.data_type)

            print()

            print("Valor")
            print(respuesta.value)

        else:

            print("Error")
            print()
            print(respuesta.error)

        self.pause()

    async def walk(self):

        self.clear()

        self.title("SNMP WALK")

        device = input("Dispositivo: ")

        profile = self.select_profile(device)

        if profile is False:

            return

        print()

        oid = input("OID u objeto MIB: ")

        print()
        print("Consultando...")

        respuesta = await self.service.walk(
            device,
            oid,
            profile,
        )

        print()

        if respuesta.success:

            print(f"\nObjetos encontrados: {len(respuesta.items)}")
            print()

            for item in respuesta.items:

                print(item.oid)
                print(item.data_type)
                print(item.value)

                self.line()

        else:

            print("Error")
            print()
            print(respuesta.error)

        self.pause()

    async def get_bulk(self):

        self.clear()

        self.title("SNMP GETBULK")

        device = input("Dispositivo: ")

        profile = self.select_profile(device)

        if profile is False:

            return

        print()

        oid = input("OID u objeto MIB: ")

        non_repeaters = input("Non Repeaters [0]: ")

        max_repetitions = input("Max Repetitions [10]: ")

        if non_repeaters == "":

            non_repeaters = 0

        else:

            non_repeaters = int(non_repeaters)

        if max_repetitions == "":

            max_repetitions = 10

        else:

            max_repetitions = int(max_repetitions)

        print()
        print("Consultando...")

        respuesta = await self.service.get_bulk(
            device,
            oid,
            non_repeaters,
            max_repetitions,
            profile,
        )

        print()

        if respuesta.success:

            print(f"Objetos encontrados: {len(respuesta.items)}")
            print()

            for item in respuesta.items:

                print(item.oid)
                print(item.data_type)
                print(item.value)

                self.line()

        else:

            print("Error")
            print()
            print(respuesta.error)

        self.pause()
        
    def select_profile(self, device_name):

        device = self.service.device(device_name)

        if device is None:

            print("\nDispositivo no encontrado.")

            self.pause()

            return False

        perfiles = self.service.profiles()

        print()

        print("Perfil SNMP")
        print()

        print(f"1. Perfil por defecto ({device.profile})")

        for i, perfil in enumerate(perfiles, start=2):

            print(f"{i}. {perfil.name}")

        print()

        opcion = input("Seleccione [1]: ").strip()

        if opcion == "":

            return None

        if opcion == "1":

            return None

        try:

            indice = int(opcion) - 2

            return perfiles[indice].name

        except:

            return None

    async def set(self):

        self.clear()

        self.title("SNMP SET")

        device = input("Dispositivo: ")

        profile = self.select_profile(device)

        if profile is False:

            return

        print()

        oid = input("OID u objeto MIB: ")

        value = input("Nuevo valor: ")

        print()
        print("Actualizando...")

        respuesta = await self.service.set(
            device,
            oid,
            value,
            profile,
        )

        print()

        if respuesta.success:

            print("Actualización exitosa")
            print()

            print("OID")
            print(respuesta.oid)

            print()

            print("Tipo")
            print(respuesta.data_type)

            print()

            print("Valor")
            print(respuesta.value)

        else:

            print("Error")
            print()
            print(respuesta.error)

        self.pause()

    def search(self):

        self.clear()

        self.title("EXPLORADOR DE MIB")

        texto = input("Buscar: ")

        resultados = self.service.search(texto)

        print()

        if not resultados:

            print("No se encontraron resultados.")

            self.pause()

            return

        for i, obj in enumerate(resultados[:30], start=1):

            print(f"{i:2}. {obj.name}")
            print(f"    {obj.module}")

        print()

        opcion = input("Seleccione un número (ENTER para volver): ")

        if opcion == "":

            return

        try:

            obj = resultados[int(opcion) - 1]

        except:

            return

        self.clear()

        self.title(obj.name)

        print("Módulo")
        print(obj.module)
        print()

        print("OID")
        print(obj.oid)
        print()

        print("Tipo")
        print(obj.syntax)
        print()

        print("Acceso")
        print(obj.access)
        print()

        print("Estado")
        print(obj.status)
        print()

        print("Descripción")
        print(obj.description)

        self.pause()
