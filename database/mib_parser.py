import re

from models.mib_object import MIBObject


class MIBParser:

    #
    # Declaraciones
    #

    object_identifier_regex = re.compile(
        r"^([A-Za-z0-9\-]+)\s+OBJECT IDENTIFIER"
    )

    object_type_regex = re.compile(
        r"^([A-Za-z0-9\-]+)\s+OBJECT-TYPE"
    )

    module_identity_regex = re.compile(
        r"^([A-Za-z0-9\-]+)\s+MODULE-IDENTITY"
    )

    notification_regex = re.compile(
        r"^([A-Za-z0-9\-]+)\s+NOTIFICATION-TYPE"
    )

    #
    # Campos
    #

    syntax_regex = re.compile(
        r"^\s+SYNTAX\s+(.+)"
    )

    access_regex = re.compile(
        r"^\s+MAX-ACCESS\s+(.+)"
    )

    status_regex = re.compile(
        r"^\s+STATUS\s+(.+)"
    )

    description_regex = re.compile(
        r"^\s+DESCRIPTION\s*$"
    )

    #
    # ::= { padre numero }
    #

    assign_regex = re.compile(
        r"::=\s*\{\s*([A-Za-z0-9\-]+)\s+([0-9]+)\s*\}"
    )

    def parse(self, module, file):

        objetos = []

        actual = None

        leyendo_descripcion = False

        descripcion = []

        with open(file, "r", encoding="utf-8", errors="ignore") as f:

            for linea in f:

                #
                # OBJECT IDENTIFIER
                #

                m = self.object_identifier_regex.match(linea)

                if m:

                    if actual:

                        objetos.append(actual)

                    actual = MIBObject(
                        module=module,
                        name=m.group(1),
                        declaration="OBJECT IDENTIFIER",
                    )

                    leyendo_descripcion = False

                    descripcion = []

                    continue

                #
                # OBJECT-TYPE
                #

                m = self.object_type_regex.match(linea)

                if m:

                    if actual:

                        objetos.append(actual)

                    actual = MIBObject(
                        module=module,
                        name=m.group(1),
                        declaration="OBJECT-TYPE",
                    )

                    leyendo_descripcion = False

                    descripcion = []

                    continue

                #
                # MODULE-IDENTITY
                #

                m = self.module_identity_regex.match(linea)

                if m:

                    if actual:

                        objetos.append(actual)

                    actual = MIBObject(
                        module=module,
                        name=m.group(1),
                        declaration="MODULE-IDENTITY",
                    )

                    leyendo_descripcion = False

                    descripcion = []

                    continue

                #
                # NOTIFICATION-TYPE
                #

                m = self.notification_regex.match(linea)

                if m:

                    if actual:

                        objetos.append(actual)

                    actual = MIBObject(
                        module=module,
                        name=m.group(1),
                        declaration="NOTIFICATION-TYPE",
                    )

                    leyendo_descripcion = False

                    descripcion = []

                    continue

                if actual is None:

                    continue

                #
                # SYNTAX
                #

                m = self.syntax_regex.match(linea)

                if m:

                    actual.syntax = m.group(1).strip()

                    continue

                #
                # ACCESS
                #

                m = self.access_regex.match(linea)

                if m:

                    actual.access = m.group(1).strip()

                    continue

                #
                # STATUS
                #

                m = self.status_regex.match(linea)

                if m:

                    actual.status = m.group(1).strip()

                    continue

                #
                # DESCRIPTION
                #

                if self.description_regex.match(linea):

                    leyendo_descripcion = True

                    descripcion = []

                    continue

                if leyendo_descripcion:

                    texto = linea.strip()

                    if texto.startswith('"'):

                        texto = texto[1:]

                    if texto.endswith('"'):

                        texto = texto[:-1]

                        descripcion.append(texto)

                        actual.description = " ".join(descripcion)

                        leyendo_descripcion = False

                    else:

                        descripcion.append(texto)

                #
                # ::= { parent number }
                #

                m = self.assign_regex.search(linea)

                if m:

                    actual.parent = m.group(1)

                    actual.number = int(m.group(2))

                    #
                    # Clasificación automática
                    #

                    if actual.declaration == "OBJECT-TYPE":

                        nombre = actual.name.lower()

                        sintaxis = actual.syntax.upper()

                        if "SEQUENCE OF" in sintaxis:

                            actual.is_table = True

                        elif nombre.endswith("entry"):

                            actual.is_entry = True

                        elif actual.parent.lower().endswith("entry"):

                            actual.is_column = True

                        else:

                            actual.is_scalar = True

            if actual:

                objetos.append(actual)

        return objetos
