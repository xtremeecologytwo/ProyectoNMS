from pathlib import Path

from models.mib_object import MIBObject


class CustomMIBLoader:

    def __init__(self):

        self.directory = Path("mibs")

        self.objects = {}

    def load(self):

        self.objects.clear()

        if not self.directory.exists():
            return

        for mib in self.directory.glob("*"):

            if mib.suffix.lower() not in [".txt", ".my", ".mib"]:
                continue

            self._parse(mib)

    def _parse(self, mib_file):

        print(f"Cargando {mib_file.name}")

        # El parser real lo construiremos
        # en el siguiente paso.
