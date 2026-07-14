from pysnmp.hlapi.v3arch.asyncio import *

from .session import usuario


async def snmp_getnext(ip, oid):

    errorIndication, errorStatus, errorIndex, varBinds = await next_cmd(
        SnmpEngine(),
        usuario(),
        await UdpTransportTarget.create((ip, 161)),
        ContextData(),
        ObjectType(ObjectIdentity(oid)),
        lexicographicMode=False,
    )

    if errorIndication:
        print(errorIndication)
        return

    if errorStatus:
        print(errorStatus.prettyPrint())
        return

    for varBind in varBinds:
        print(varBind.prettyPrint())
