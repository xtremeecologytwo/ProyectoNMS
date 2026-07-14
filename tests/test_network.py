import asyncio

from services.network_manager import NetworkManager


async def main():

    network = NetworkManager()

    device = network.devices.get("PC1")

    print(device)

    respuesta = await network.get(
        "PC1",
        "sysDescr"
    )

    print()
    print("Éxito :", respuesta.success)
    print("OID   :", respuesta.oid)
    print("Valor :", respuesta.value)
    print("Error :", respuesta.error)


if __name__ == "__main__":
    asyncio.run(main())
