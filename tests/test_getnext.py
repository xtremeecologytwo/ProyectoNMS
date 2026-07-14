import asyncio

from pysnmp.hlapi.v3arch.asyncio import *


async def main():

    engine = SnmpEngine()

    errorIndication, errorStatus, errorIndex, varBinds = await next_cmd(
        engine,
        UsmUserData(
            userName="usuarioPC1",
            authKey="Admin123",
            privKey="Admin123",
            authProtocol=USM_AUTH_HMAC96_MD5,
            privProtocol=USM_PRIV_CBC56_DES,
        ),
        await UdpTransportTarget.create(("10.0.0.2", 161)),
        ContextData(),
        ObjectType(ObjectIdentity("1.3.6.1.2.1.1.1.0")),
    )

    print(errorIndication)
    print(errorStatus)
    print(errorIndex)
    print(varBinds)


asyncio.run(main())
