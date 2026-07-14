import asyncio

from ui.menu import Menu
from services.monitor_service import MonitorService


class MonitorMenu(Menu):

    def __init__(self):

        self.service = MonitorService()

    def show(self):

        self.clear()

        self.title("MONITOREO")

        estados = asyncio.run(
            self.service.get_status()
        )

        for estado in estados:

            print(f"Nombre      : {estado['name']}")
            print(f"IP          : {estado['ip']}")

            if estado["online"]:
                print("Estado      : ONLINE")
            else:
                print("Estado      : OFFLINE")

            if estado["hostname"]:
                print(f"Hostname    : {estado['hostname']}")

            if estado["contact"]:
                print(f"Contacto    : {estado['contact']}")

            if estado["location"]:
                print(f"Ubicación   : {estado['location']}")

            if estado["uptime"]:
                print(f"Uptime      : {estado['uptime']}")

            if estado["description"]:

                print()
                print("Descripción")
                print(estado["description"])

            self.line()

        self.pause()
