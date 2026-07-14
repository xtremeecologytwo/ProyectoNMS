from snmp.translator import SNMPTranslator


class OIDResolver:

    def __init__(self, database):

        self.translator = SNMPTranslator(database)

    def resolve(self, oid):

        return self.translator.resolve(oid)
