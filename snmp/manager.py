from pysnmp.hlapi.v3arch.asyncio import *

from snmp.resolver import OIDResolver
from models.device import Device
from models.snmp_response import SNMPResponse


class SNMPManager:

    def __init__(self, database=None, profiles=None):

        self.database = database

        self.profiles = profiles

        self.resolver = OIDResolver(database)

        from snmp.translator import SNMPTranslator

        self.translator = SNMPTranslator(database)

    #
    # Para GET / SET / GETNEXT
    #

    def _resolve_scalar(self, oid):

        oid = self.resolver.resolve(oid)

        if oid and oid[0].isdigit():

            if not oid.endswith(".0"):

                oid += ".0"

        return oid

    #
    # Para WALK / GETBULK
    #

    def _resolve_node(self, oid):

        return self.resolver.resolve(oid)

    def _user_data(
        self,
        device: Device,
        profile_name=None,
    ):

        #
        # Perfil temporal
        #

        if profile_name:

            profile = self.profiles.get(profile_name)

        #
        # Perfil del dispositivo
        #

        else:

            profile = self.profiles.get(device.profile)

        if profile is None:

            raise ValueError(
                "Perfil SNMP no encontrado."
            )

        auth_protocol = (
            USM_AUTH_HMAC96_MD5
            if profile.auth_protocol.upper() == "MD5"
            else USM_AUTH_HMAC96_SHA
        )

        priv_protocol = (
            USM_PRIV_CBC56_DES
            if profile.priv_protocol.upper() == "DES"
            else USM_PRIV_CFB128_AES
        )

        return UsmUserData(
            userName=profile.username,
            authKey=profile.auth_password,
            privKey=profile.priv_password,
            authProtocol=auth_protocol,
            privProtocol=priv_protocol,
        )
    def _format_value(self, value):

        tipo = value.__class__.__name__

        #
        # OCTET STRING
        #

        if tipo == "OctetString":

            try:

                datos = bytes(value)

                #
                # Si está vacío
                #

                if len(datos) == 0:

                    return tipo, ""

                #
                # Si todos son ASCII imprimibles
                #

                if all(32 <= b <= 126 for b in datos):

                    return tipo, datos.decode()

                #
                # Mostrar hexadecimal estilo MAC
                #

                return (
                    tipo,
                    ":".join(f"{b:02X}" for b in datos)
                )

            except:

                return tipo, value.prettyPrint()

        #
        # TIMETICKS
        #

        if tipo == "TimeTicks":

            ticks = int(value)

            dias = ticks // 8640000

            resto = ticks % 8640000

            horas = resto // 360000

            resto %= 360000

            minutos = resto // 6000

            resto %= 6000

            segundos = resto // 100

            centesimas = resto % 100

            if dias:

                texto = (
                    f"({ticks}) "
                    f"{dias}d "
                    f"{horas:02}:{minutos:02}:{segundos:02}.{centesimas:02}"
                )

            else:

                texto = (
                    f"({ticks}) "
                    f"{horas}:{minutos:02}:{segundos:02}.{centesimas:02}"
                )

            return tipo, texto

        #
        # INTEGER
        #

        if tipo == "Integer":

            return tipo, str(int(value))

        #
        # COUNTER32
        #

        if tipo == "Counter32":

            return tipo, str(int(value))

        #
        # COUNTER64
        #

        if tipo == "Counter64":

            return tipo, str(int(value))

        #
        # GAUGE32
        #

        if tipo == "Gauge32":

            return tipo, str(int(value))

        #
        # Unsigned32
        #

        if tipo == "Unsigned32":

            return tipo, str(int(value))

        #
        # IP
        #

        if tipo == "IpAddress":

            return tipo, value.prettyPrint()

        #
        # OID
        #

        if tipo == "ObjectIdentifier":

            return tipo, self.translator.translate(
                value.prettyPrint()
            )

        return tipo, value.prettyPrint()

    async def get(self, device: Device, oid: str, profile=None,):

        oid = self._resolve_scalar(oid)

        errorIndication, errorStatus, errorIndex, varBinds = await get_cmd(
            SnmpEngine(),
            self._user_data(device, profile,),
            await UdpTransportTarget.create((device.ip, device.port)),
            ContextData(),
            ObjectType(ObjectIdentity(oid)),
        )

        if errorIndication:

            return SNMPResponse(
                success=False,
                error=str(errorIndication),
            )

        if errorStatus:

            return SNMPResponse(
                success=False,
                error=errorStatus.prettyPrint(),
            )

        vb = varBinds[0]

        tipo, valor = self._format_value(vb[1])

        return SNMPResponse(
            success=True,
            oid=self.translator.translate(str(vb[0])),
            value=valor,
            data_type=tipo,
        )

    async def get_next(self, device: Device, oid: str, profile=None,):

        oid = self._resolve_scalar(oid)

        errorIndication, errorStatus, errorIndex, varBinds = await next_cmd(
            SnmpEngine(),
            self._user_data(device, profile,),
            await UdpTransportTarget.create((device.ip, device.port)),
            ContextData(),
            ObjectType(ObjectIdentity(oid)),
        )

        if errorIndication:

            return SNMPResponse(
                success=False,
                error=str(errorIndication),
            )

        if errorStatus:

            return SNMPResponse(
                success=False,
                error=errorStatus.prettyPrint(),
            )

        if not varBinds:

            return SNMPResponse(
                success=False,
                error="No se recibió respuesta.",
            )

        vb = varBinds[0]

        tipo, valor = self._format_value(vb[1])

        return SNMPResponse(
            success=True,
            oid=self.translator.translate(str(vb[0])),
            value=valor,
            data_type=tipo,
        )

    async def walk(self, device: Device, oid: str, profile=None,):

        oid = self._resolve_node(oid)

        respuesta = SNMPResponse(success=True)

        iterator = walk_cmd(
            SnmpEngine(),
            self._user_data(device, profile,),
            await UdpTransportTarget.create((device.ip, device.port)),
            ContextData(),
            ObjectType(ObjectIdentity(oid)),
            lexicographicMode=False,
        )

        async for (
            errorIndication,
            errorStatus,
            errorIndex,
            varBinds,
        ) in iterator:

            if errorIndication:

                return SNMPResponse(
                    success=False,
                    error=str(errorIndication),
                )

            if errorStatus:

                return SNMPResponse(
                    success=False,
                    error=errorStatus.prettyPrint(),
                )

            vb = varBinds[0]
            tipo, valor = self._format_value(vb[1])

            respuesta.items.append(
                SNMPResponse(
                    success=True,
                    oid=self.translator.translate(str(vb[0])),
                    value=valor,
                    data_type=tipo,
                )
            )

        return respuesta
    
    async def get_bulk(
        self,
        device: Device,
        oid: str,
        non_repeaters: int = 0,
        max_repetitions: int = 10,
        profile=None,
    ):

        oid = self._resolve_node(oid)

        respuesta = SNMPResponse(success=True)

        iterator = bulk_walk_cmd(
            SnmpEngine(),
            self._user_data(device, profile,),
            await UdpTransportTarget.create((device.ip, device.port)),
            ContextData(),
            non_repeaters,
            max_repetitions,
            ObjectType(ObjectIdentity(oid)),
            lexicographicMode=False,
        )

        async for (
            errorIndication,
            errorStatus,
            errorIndex,
            varBinds,
        ) in iterator:

            if errorIndication:

                return SNMPResponse(
                    success=False,
                    error=str(errorIndication),
                )

            if errorStatus:

                return SNMPResponse(
                    success=False,
                    error=errorStatus.prettyPrint(),
                )

            for vb in varBinds:

                tipo, valor = self._format_value(vb[1])

                respuesta.items.append(
                    SNMPResponse(
                        success=True,
                        oid=self.translator.translate(str(vb[0])),
                        value=valor,
                        data_type=tipo,
                    )
                )

        return respuesta

    async def set(self, device: Device, oid: str, value: str, profile=None,):

        oid = self._resolve_scalar(oid)

        errorIndication, errorStatus, errorIndex, varBinds = await set_cmd(
            SnmpEngine(),
            self._user_data(device, profile,),
            await UdpTransportTarget.create((device.ip, device.port)),
            ContextData(),
            ObjectType(
                ObjectIdentity(oid),
                OctetString(value)
            ),
        )

        if errorIndication:

            return SNMPResponse(
                success=False,
                error=str(errorIndication),
            )

        if errorStatus:

            return SNMPResponse(
                success=False,
                error=errorStatus.prettyPrint(),
            )

        vb = varBinds[0]

        tipo, valor = self._format_value(vb[1])

        return SNMPResponse(
            success=True,
            oid=self.translator.translate(str(vb[0])),
            value=valor,
            data_type=tipo,
        )
