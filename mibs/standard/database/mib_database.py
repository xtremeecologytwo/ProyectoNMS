from pathlib import Path


class MIBDatabase:

    def __init__(self):

        self.modules = {}

        self.files = []

    def load(self, folder):

        folder = Path(folder)

        if not folder.exists():
            return

        extensiones = {
            ".txt",
            ".my",
            ".mib",
            ".txt.gz"
        }

        for archivo in folder.rglob("*"):

            if archivo.is_dir():
                continue

            nombre = archivo.name.lower()

            if any(nombre.endswith(ext) for ext in extensiones):

                self.files.append(archivo)

                self.modules[archivo.stem] = archivo

    def count(self):

        return len(self.modules)

    def module_names(self):

        return sorted(self.modules.keys())
