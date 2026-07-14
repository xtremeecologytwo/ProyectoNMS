from services.network_manager import NetworkManager


class SNMPService:

    def __init__(self):

        self.network = NetworkManager()

    #
    # ==========================
    # Dispositivos
    # ==========================
    #

    def device(self, name):

        return self.network.devices.get(name)

    def devices(self):

        return self.network.devices.all()

    def device_names(self):

        return self.network.devices.names()

    #
    # ==========================
    # Perfiles
    # ==========================
    #

    def profile(self, name):

        return self.network.profiles.get(name)

    def profiles(self):

        return self.network.profiles.all()

    def profile_names(self):

        return self.network.profiles.names()

    #
    # ==========================
    # SNMP
    # ==========================
    #

    async def get(
        self,
        device,
        oid,
        profile=None,
    ):

        return await self.network.get(
            device,
            oid,
            profile,
        )

    async def get_next(
        self,
        device,
        oid,
        profile=None,
    ):

        return await self.network.get_next(
            device,
            oid,
            profile,
        )

    async def walk(
        self,
        device,
        oid,
        profile=None,
    ):

        return await self.network.walk(
            device,
            oid,
            profile,
        )

    async def get_bulk(
        self,
        device,
        oid,
        non_repeaters,
        max_repetitions,
        profile=None,
    ):

        return await self.network.get_bulk(
            device,
            oid,
            non_repeaters,
            max_repetitions,
            profile,
        )

    async def set(
        self,
        device,
        oid,
        value,
        profile=None,
    ):

        return await self.network.set(
            device,
            oid,
            value,
            profile,
        )

    #
    # ==========================
    # MIB
    # ==========================
    #

    def search(self, text):

        return self.network.database.search(text)

    def exists(self, name):

        return self.network.database.exists(name)

    def find(self, name):

        return self.network.database.find(name)
