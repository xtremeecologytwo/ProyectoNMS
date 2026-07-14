from dataclasses import dataclass, field


@dataclass
class SNMPResponse:

    success: bool

    oid: str = ""

    value: str = ""

    data_type: str = ""

    error: str = ""

    items: list = field(default_factory=list)
