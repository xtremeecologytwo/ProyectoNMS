from dataclasses import dataclass


@dataclass
class MIBResult:

    module: str

    name: str

    oid: str

    syntax: str

    access: str

    status: str

    description: str
