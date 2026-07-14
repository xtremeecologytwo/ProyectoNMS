import json

from pathlib import Path
from dataclasses import asdict

from models.snmp_profile import SNMPProfile


class SNMPProfileManager:

    def __init__(self, file="data/snmp_profiles.json"):

        self.file = Path(file)

        self.profiles = {}

    def load(self):

        self.profiles.clear()

        if not self.file.exists():

            return

        with open(self.file, "r", encoding="utf-8") as f:

            data = json.load(f)

        for item in data:

            profile = SNMPProfile(**item)

            self.profiles[profile.name.lower()] = profile

    def save(self):

        data = [

            asdict(profile)

            for profile in self.profiles.values()

        ]

        with open(self.file, "w", encoding="utf-8") as f:

            json.dump(
                data,
                f,
                indent=4,
                ensure_ascii=False
            )

    def add(self, profile):

        self.profiles[profile.name.lower()] = profile

        self.save()

    def update(self, profile):

        self.profiles[profile.name.lower()] = profile

        self.save()

    def remove(self, name):

        self.profiles.pop(name.lower(), None)

        self.save()

    def get(self, name):

        return self.profiles.get(name.lower())

    def exists(self, name):

        return name.lower() in self.profiles

    def all(self):

        return list(self.profiles.values())

    def names(self):

        return sorted(

            profile.name

            for profile in self.profiles.values()

        )

    def count(self):

        return len(self.profiles)
