from pysnmp.hlapi.v3arch.asyncio import *

USUARIO = "usuarioPC1"
AUTH = "Admin123"
PRIV = "Admin123"

def usuario():

    return UsmUserData(
        USUARIO,
        AUTH,
        PRIV,
        authProtocol=USM_AUTH_HMAC96_MD5,
        privProtocol=USM_PRIV_CBC56_DES,
    )
