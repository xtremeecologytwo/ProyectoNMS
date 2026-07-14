from models.device import Device


DEVICES = {

    "PC1": Device(
        name="PC1 Ubuntu",
        ip="10.0.0.2",
        username="usuarioPC1",
        auth_password="Admin123",
        priv_password="Admin123",
        auth_protocol="MD5",
        priv_protocol="DES",
    ),

    "R1": Device(
        name="Router R1",
        ip="10.0.0.1",
        username="usuario1",
        auth_password="Admin123",
        priv_password="Admin123",
        auth_protocol="MD5",
        priv_protocol="DES",
    ),

    "R2": Device(
        name="Router R2",
        ip="192.168.1.1",
        username="usuario1",
        auth_password="Admin123",
        priv_password="Admin123",
        auth_protocol="MD5",
        priv_protocol="DES",
    ),

    "R3": Device(
        name="Router R3",
        ip="172.16.0.1",
        username="usuario1",
        auth_password="Admin123",
        priv_password="Admin123",
        auth_protocol="MD5",
        priv_protocol="DES",
    ),
    
    "R4": Device(
    name="Router R4",
    ip="10.1.24.2",
    username="usuario1",
    auth_password="Admin123",
    priv_password="Admin123",
    auth_protocol="MD5",
    priv_protocol="DES",
    ),
}
