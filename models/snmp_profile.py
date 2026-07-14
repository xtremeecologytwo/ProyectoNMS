from dataclasses import dataclass


@dataclass
class SNMPProfile:

    name: str

    version: str = "3"

    security_level: str = "authPriv"

    username: str = ""

    auth_protocol: str = "MD5"

    auth_password: str = ""

    priv_protocol: str = "DES"

    priv_password: str = ""
