import json
from pathlib import Path
from dataclasses import asdict

from models.device import Device


class DeviceManager:

    def __init__(self, file="data/devices.json"):

        self.file = Path(file)

        self.devices = {}

    def load(self):

        self.devices.clear()

        if not self.file.exists():
            return

        with open(self.file, "r", encoding="utf-8") as f:
            data = json.load(f)

        for item in data:

            device = Device(**item)

            self.devices[device.name.lower()] = device

    def save(self):

        data = [
            asdict(device)
            for device in self.devices.values()
        ]

        with open(self.file, "w", encoding="utf-8") as f:

            json.dump(
                data,
                f,
                indent=4,
                ensure_ascii=False
            )

    def add(self, device: Device):

        self.devices[device.name.lower()] = device

        self.save()

    def update(self, device: Device):

        self.devices[device.name.lower()] = device

        self.save()

    def remove(self, name: str):

        self.devices.pop(name.lower(), None)

        self.save()

    def get(self, name: str):

        return self.devices.get(name.lower())

    def exists(self, name: str):

        return name.lower() in self.devices

    def all(self):

        return list(self.devices.values())

    def count(self):

        return len(self.devices)

    def names(self):

        return sorted(
            device.name
            for device in self.devices.values()
        )
