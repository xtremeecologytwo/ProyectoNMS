from dataclasses import dataclass


@dataclass
class MIBObject:

    module: str

    name: str

    oid: str = ""

    parent: str = ""

    number: int | None = None

    #
    # Tipo ASN.1
    #

    declaration: str = ""

    #
    # Para OBJECT-TYPE
    #

    syntax: str = ""

    access: str = ""

    status: str = ""

    description: str = ""

    #
    # Clasificación
    #

    is_scalar: bool = False

    is_table: bool = False

    is_entry: bool = False

    is_column: bool = False

    children: list = None

    def __post_init__(self):

        if self.children is None:

            self.children = []
