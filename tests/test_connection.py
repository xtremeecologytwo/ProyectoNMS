import asyncio

from services.device_service import DeviceService


async def main():

    service = DeviceService()

    ok, mensaje = await service.test_connection("PC1")

    print()

    print("Estado :", ok)

    print()

    print(mensaje)


if __name__ == "__main__":

    asyncio.run(main())
