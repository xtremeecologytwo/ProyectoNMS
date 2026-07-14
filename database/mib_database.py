from pathlib import Path

from database.mib_parser import MIBParser
from database.oid_tree import OIDTree


class MIBDatabase:

    def __init__(self):

        self._modules = {}

        self.files = []

        self.objects = {}

        self.by_name = {}

        self.by_module = {}

        self.parser = MIBParser()

        self.tree = OIDTree()

    def load(self, folder):

        folder = Path(folder)

        if not folder.exists():
            return

        extensiones = {".txt", ".my", ".mib"}

        for archivo in folder.rglob("*"):

            if not archivo.is_file():
                continue

            if archivo.suffix.lower() not in extensiones:
                continue

            self.files.append(archivo)

            self._modules[archivo.stem] = archivo

            objetos = self.parser.parse(
                archivo.stem,
                archivo
            )

            self.objects[archivo.stem] = objetos

            self.by_module[archivo.stem] = objetos

            for obj in objetos:

                self.by_name[obj.name.lower()] = obj

                self.tree.add(obj)

        self.tree.build()

        #
        # Copiar el OID calculado al objeto
        #

        for obj in self.by_name.values():

            oid = self.tree.get_oid(obj.name)

            if oid:

                obj.oid = oid

    def count(self):

        return len(self._modules)

    def module_names(self):

        return sorted(self._modules.keys())

    def modules(self):

        return sorted(self.by_module.keys())

    def module_objects(self, module):

        return self.by_module.get(module, [])

    def all_objects(self):

        return list(self.by_name.values())

    def find(self, name):

        return self.by_name.get(name.lower())

    def exists(self, name):

        return name.lower() in self.by_name

    def get_oid(self, name):

        obj = self.find(name)

        if obj:

            return obj.oid

        return None

    def search(self, text):

        text = text.lower()

        resultado = []

        for obj in self.by_name.values():

            if text in obj.name.lower():

                resultado.append(obj)

        return sorted(resultado, key=lambda x: x.name)
