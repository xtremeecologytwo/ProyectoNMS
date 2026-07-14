from pathlib import Path
import subprocess


class SNMPTranslator:

    def __init__(self, database):

        self.database = database

        proyecto = Path(__file__).resolve().parent.parent

        self.mibdir = str(proyecto / "mibs" / "standard")

    #
    # Nombre -> OID
    #

    def resolve(self, oid):

        oid = oid.strip()

        if oid and oid[0].isdigit():
            return oid

        if "::" in oid:
            oid = oid.split("::", 1)[1]

        obj = self.database.find(oid)

        if obj:
            consulta = f"{obj.module}::{obj.name}"
        else:
            consulta = oid

        comando = [
            "snmptranslate",
            "-M",
            "+" + self.mibdir,
            "-m",
            "ALL",
            "-On",
            consulta,
        ]

        resultado = subprocess.run(
            comando,
            capture_output=True,
            text=True,
        )

        if resultado.returncode == 0:
            return resultado.stdout.strip().lstrip(".")

        return oid

    #
    # OID -> Nombre
    #

    def translate(self, oid):

        comando = [
            "snmptranslate",
            "-M",
            "+" + self.mibdir,
            "-m",
            "ALL",
            "-Os",
            oid,
        ]

        resultado = subprocess.run(
            comando,
            capture_output=True,
            text=True,
        )

        if resultado.returncode == 0:

            return resultado.stdout.strip()

        return oid
