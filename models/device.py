from dataclasses import dataclass


@dataclass
class Device:

    name: str

    ip: str

    profile: str

    port: int = 161
