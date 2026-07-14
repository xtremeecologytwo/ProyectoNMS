from pysnmp.hlapi.v3arch.asyncio import *

from .session import usuario


async def snmp_walk(ip, oid):

    async for (
        errorIndication,
        errorStatus,
        errorIndex,
        varBinds,
    ) in walk_cmd(
        SnmpEngine(),
        usuario(),
        await UdpTransportTarget.create((ip, 161)),
        ContextData(),
        ObjectType(ObjectIdentity(oid)),
        lexicographicMode=False,
    ):

        if errorIndication:
            print(errorIndication)
            break

        if errorStatus:
            print(errorStatus.prettyPrint())
            break

        for vb in varBinds:
            print(vb.prettyPrint())
