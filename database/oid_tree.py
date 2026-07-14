class OIDNode:

    def __init__(self, name, number=None):

        self.name = name

        self.number = number

        self.parent_name = None

        self.oid = ""


class OIDTree:

    def __init__(self):

        self.nodes = {}

        #
        # Raíz ASN.1
        #

        iso = OIDNode("iso", 1)
        iso.oid = "1"

        self.nodes["iso"] = iso

    def add(self, obj):

        if obj.name not in self.nodes:

            self.nodes[obj.name] = OIDNode(
                obj.name,
                obj.number
            )

        node = self.nodes[obj.name]

        node.number = obj.number

        node.parent_name = obj.parent

    def build(self):

        changed = True

        while changed:

            changed = False

            for node in self.nodes.values():

                #
                # Ya resuelto
                #

                if node.oid:

                    continue

                #
                # Sin padre
                #

                if not node.parent_name:

                    continue

                parent = self.nodes.get(node.parent_name)

                if parent is None:

                    continue

                if not parent.oid:

                    continue

                if node.number is None:

                    continue

                node.oid = f"{parent.oid}.{node.number}"

                changed = True

    def get_oid(self, name):

        node = self.nodes.get(name)

        if node:

            return node.oid

        return None
