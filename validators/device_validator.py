import ipaddress


class DeviceValidator:

    @staticmethod
    def validate_ip(ip):

        try:

            ipaddress.ip_address(ip)

            return True, ""

        except ValueError:

            return False, "La dirección IP no es válida."

    @staticmethod
    def validate_auth(protocol):

        protocol = protocol.upper()

        if protocol not in ("MD5", "SHA"):

            return (
                False,
                "El protocolo de autenticación debe ser MD5 o SHA."
            )

        return True, ""

    @staticmethod
    def validate_priv(protocol):

        protocol = protocol.upper()

        if protocol not in ("DES", "AES"):

            return (
                False,
                "El protocolo de privacidad debe ser DES o AES."
            )

        return True, ""

    @staticmethod
    def validate_port(port):

        try:

            port = int(port)

        except ValueError:

            return False, "El puerto debe ser numérico."

        if port < 1 or port > 65535:

            return (
                False,
                "El puerto debe estar entre 1 y 65535."
            )

        return True, ""
