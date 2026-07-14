from models.device import Device

from validators.device_validator import DeviceValidator

from services.device_manager import DeviceManager
from snmp.manager import SNMPManager
from database.mib_database import MIBDatabase


class DeviceService:

    def __init__(self):

        self.db = MIBDatabase()

        self.db.load("mibs")

        self.manager = DeviceManager()

        self.manager.load()

        self.snmp = SNMPManager(self.db)

    async def test_connection(self, name):

        device = self.manager.get(name)

        if device is None:

            return False, "Dispositivo no encontrado."

        respuesta = await self.snmp.get(
            device,
            "sysDescr"
        )

        if respuesta.success:

            return True, respuesta.value

        return False, respuesta.error

    def add_device(
        self,
        name,
        ip,
        username,
        auth_password,
        priv_password,
        auth_protocol,
        priv_protocol,
        port=161,
    ):

        if self.manager.exists(name):

            return False, "Ya existe un dispositivo con ese nombre."

        ok, mensaje = DeviceValidator.validate_ip(ip)

        if not ok:

            return False, mensaje

        ok, mensaje = DeviceValidator.validate_auth(auth_protocol)

        if not ok:

            return False, mensaje

        ok, mensaje = DeviceValidator.validate_priv(priv_protocol)

        if not ok:

            return False, mensaje

        ok, mensaje = DeviceValidator.validate_port(port)

        if not ok:

            return False, mensaje

        device = Device(

            name=name,

            ip=ip,

            username=username,

            auth_password=auth_password,

            priv_password=priv_password,

            auth_protocol=auth_protocol.upper(),

            priv_protocol=priv_protocol.upper(),

            port=int(port),

        )

        self.manager.add(device)

        return True, "Dispositivo agregado correctamente."

    def delete_device(self, name):

        if not self.manager.exists(name):

            return False, "El dispositivo no existe."

        self.manager.remove(name)

        return True, "Dispositivo eliminado correctamente."

    def update_device(
        self,
        current_name,
        name,
        ip,
        username,
        auth_password,
        priv_password,
        auth_protocol,
        priv_protocol,
        port,
    ):

        device = self.manager.get(current_name)

        if device is None:

            return False, "Dispositivo no encontrado."

        if ip.strip():

            ok, mensaje = DeviceValidator.validate_ip(ip)

            if not ok:

                return False, mensaje

        if auth_protocol.strip():

            ok, mensaje = DeviceValidator.validate_auth(auth_protocol)

            if not ok:

                return False, mensaje

        if priv_protocol.strip():

            ok, mensaje = DeviceValidator.validate_priv(priv_protocol)

            if not ok:

                return False, mensaje

        if str(port).strip():

            ok, mensaje = DeviceValidator.validate_port(port)

            if not ok:

                return False, mensaje

        if name.strip():

            if (
                name.lower() != current_name.lower()
                and self.manager.exists(name)
            ):

                return False, "Ya existe un dispositivo con ese nombre."

            self.manager.remove(current_name)

            device.name = name

        if ip.strip():

            device.ip = ip

        if username.strip():

            device.username = username

        if auth_password.strip():

            device.auth_password = auth_password

        if priv_password.strip():

            device.priv_password = priv_password

        if auth_protocol.strip():

            device.auth_protocol = auth_protocol.upper()

        if priv_protocol.strip():

            device.priv_protocol = priv_protocol.upper()

        if str(port).strip():

            device.port = int(port)

        self.manager.update(device)

        return True, "Dispositivo actualizado correctamente."
