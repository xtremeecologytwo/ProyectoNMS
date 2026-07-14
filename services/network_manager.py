from database.mib_database import MIBDatabase

from services.device_manager import DeviceManager
from services.snmp_profile_manager import SNMPProfileManager

from snmp.manager import SNMPManager


class NetworkManager:

    def __init__(self):

        self.database = MIBDatabase()

        self.database.load("mibs")

        self.devices = DeviceManager()

        self.devices.load()

        self.profiles = SNMPProfileManager()

        self.profiles.load()

        self.snmp = SNMPManager(
            self.database,
            self.profiles
        )

    async def get(
        self,
        device_name,
        oid,
        profile=None,
    ):

        device = self.devices.get(device_name)

        if device is None:

            raise ValueError(
                f"Dispositivo '{device_name}' no encontrado."
            )

        return await self.snmp.get(
            device,
            oid,
            profile,
        )

    async def get_next(
        self,
        device_name,
        oid,
        profile=None,
    ):

        device = self.devices.get(device_name)

        if device is None:

            raise ValueError(
                f"Dispositivo '{device_name}' no encontrado."
            )

        return await self.snmp.get_next(
            device,
            oid,
            profile,
        )

    async def walk(
        self,
        device_name,
        oid,
        profile=None,
    ):

        device = self.devices.get(device_name)

        if device is None:

            raise ValueError(
                f"Dispositivo '{device_name}' no encontrado."
            )

        return await self.snmp.walk(
            device,
            oid,
            profile,
        )

    async def get_bulk(
        self,
        device_name,
        oid,
        non_repeaters,
        max_repetitions,
        profile=None,
    ):

        device = self.devices.get(device_name)

        if device is None:

            raise ValueError(
                f"Dispositivo '{device_name}' no encontrado."
            )

        return await self.snmp.get_bulk(
            device,
            oid,
            non_repeaters,
            max_repetitions,
            profile,
        )

    async def set(
        self,
        device_name,
        oid,
        value,
        profile=None,
    ):

        device = self.devices.get(device_name)

        if device is None:

            raise ValueError(
                f"Dispositivo '{device_name}' no encontrado."
            )

        return await self.snmp.set(
            device,
            oid,
            value,
            profile,
        )
