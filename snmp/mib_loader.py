from pathlib import Path

from models.mib_object import MIBObject


class MIBLoader:

    def __init__(self, mib_directory="mibs"):

        self.directory = Path(mib_directory)

        self.objects = {}

        self.files = []

    def discover(self):
        """
        Busca todos los archivos MIB del proyecto.
        """

        self.files = []

        if not self.directory.exists():
            return []

        for extension in ("*.my", "*.txt", "*.mib"):
            self.files.extend(self.directory.glob(extension))

        self.files.sort()

        return self.files

    def load(self):
        """
        Por ahora solo descubre las MIB disponibles.
        """

        self.objects.clear()

        return self.discover()
