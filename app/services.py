import requests


def obtener_usuario(user_id: str) -> dict:
    url = f"https://api.ejemplo.com/users/{user_id}"
    resp = requests.get(url, timeout=5)
    resp.raise_for_status()
    return resp.json()

