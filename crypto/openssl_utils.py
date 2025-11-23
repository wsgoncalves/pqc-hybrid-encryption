import base64
def b64encode(data: bytes) -> str:
    return base64.b64encode(data).decode()
