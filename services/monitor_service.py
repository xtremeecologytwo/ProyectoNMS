import asyncio

from services.network_manager import NetworkManager


class MonitorService:

    def __init__(self):

        self.network = NetworkManager()

    async def _device_status(self, device):

        estado = {
            "name": device.name,
            "ip": device.ip,
            "online": False,
            "description": "",
            "hostname": "",
            "contact": "",
            "location": "",
            "uptime": ""
        }

        try:

            descripcion = self.network.get(device.name, "sysDescr")
            hostname = self.network.get(device.name, "sysName")
            contacto = self.network.get(device.name, "sysContact")
            ubicacion = self.network.get(device.name, "sysLocation")
            uptime = self.network.get(device.name, "sysUpTime")

            descripcion, hostname, contacto, ubicacion, uptime = await asyncio.gather(
                descripcion,
                hostname,
                contacto,
                ubicacion,
                uptime,
                return_exceptions=True
            )

            if not isinstance(descripcion, Exception) and descripcion.success:
                estado["online"] = True
                estado["description"] = descripcion.value

            if not isinstance(hostname, Exception) and hostname.success:
                estado["hostname"] = hostname.value

            if not isinstance(contacto, Exception) and contacto.success:
                estado["contact"] = contacto.value

            if not isinstance(ubicacion, Exception) and ubicacion.success:
                estado["location"] = ubicacion.value

            if not isinstance(uptime, Exception) and uptime.success:
                estado["uptime"] = uptime.value

        except Exception:

            pass

        return estado

    async def get_status(self):

        tareas = []

        for device in self.network.devices.all():

            tareas.append(
                self._device_status(device)
            )

        return await asyncio.gather(*tareas)
