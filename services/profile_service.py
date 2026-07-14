from models.snmp_profile import SNMPProfile
from services.snmp_profile_manager import SNMPProfileManager


class ProfileService:

    def __init__(self):

        self.manager = SNMPProfileManager()

        self.manager.load()

    def all(self):

        return self.manager.all()

    def names(self):

        return self.manager.names()

    def get(self, name):

        return self.manager.get(name)

    def exists(self, name):

        return self.manager.exists(name)

    def add(
        self,
        name,
        version,
        security_level,
        username,
        auth_protocol,
        auth_password,
        priv_protocol,
        priv_password,
    ):

        profile = SNMPProfile(

            name=name,

            version=version,

            security_level=security_level,

            username=username,

            auth_protocol=auth_protocol,

            auth_password=auth_password,

            priv_protocol=priv_protocol,

            priv_password=priv_password,
        )

        self.manager.add(profile)

    def update(
        self,
        name,
        version,
        security_level,
        username,
        auth_protocol,
        auth_password,
        priv_protocol,
        priv_password,
    ):

        profile = SNMPProfile(

            name=name,

            version=version,

            security_level=security_level,

            username=username,

            auth_protocol=auth_protocol,

            auth_password=auth_password,

            priv_protocol=priv_protocol,

            priv_password=priv_password,
        )

        self.manager.update(profile)

    def remove(self, name):

        self.manager.remove(name)
