from services.device_manager import DeviceManager

manager = DeviceManager()

manager.load()

print("=" * 60)
print("DEVICE MANAGER")
print("=" * 60)

print()

print("Cantidad:", manager.count())

print()

print("Nombres:")

for name in manager.names():

    print("-", name)

print()

print("Existe PC1:", manager.exists("PC1"))

print("Existe R4 :", manager.exists("R4"))

print("Existe SW1:", manager.exists("SW1"))

print()

device = manager.get("PC1")

print(device)
