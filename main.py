from ui.menu import Menu
from ui.device_menu import DeviceMenu
from ui.snmp_menu import SNMPMenu
from ui.monitor_menu import MonitorMenu
from ui.profile_menu import ProfileMenu


menu = Menu()

while True:

    menu.clear()

    menu.title("XAVIER NETWORK MANAGEMENT SYSTEM")

    menu.option(1, "Administrar dispositivos")
    menu.option(2, "Consultas SNMP")
    menu.option(3, "Base de datos MIB")
    menu.option(4, "Monitoreo")
    menu.option(5, "Perfiles SNMP")
    menu.option(0, "Salir")

    print()

    opcion = input("Seleccione una opción: ")

    if opcion == "1":

        DeviceMenu().show()

    elif opcion == "2":

        SNMPMenu().show()

    elif opcion == "3":

        print("\nBase de datos MIB (pendiente de integrar).")
        menu.pause()

    elif opcion == "4":

        MonitorMenu().show()

    elif opcion == "5":

        ProfileMenu().show()

    elif opcion == "0":

        break
