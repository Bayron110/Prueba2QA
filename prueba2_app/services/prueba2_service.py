import requests
from datetime import datetime

from ..models import Prueba2

URL_API = "https://randomuser.me/api/?page=1&results=50&seed=abc"


def obtener_usuarios():
    respuesta = requests.get(URL_API)

    if respuesta.status_code != 200:
        print("Error al obtener usuarios")
        return []

    return respuesta.json().get("results", [])


def cargar_usuarios():
    if Prueba2.objects.count():
        return "Usuarios ya cargados"

    usuarios = obtener_usuarios()

    for usuario in usuarios:
        fecha = usuario["dob"]["date"]
        fecha_convertida = datetime.fromisoformat(fecha.replace("Z", "+00:00"))
        Prueba2.objects.create(
            first_name=usuario["name"]["first"],
            last_name=usuario["name"]["last"],
            email=usuario["email"],
            gender=usuario["gender"],
            country=usuario["location"]["country"],
            city=usuario["location"]["city"],
            phone=usuario["phone"],
            cell=usuario["cell"],
            birth_date=fecha_convertida,
            age=usuario["dob"]["age"],
            picture_large=usuario["picture"]["large"],
            picture_medium=usuario["picture"]["medium"],
            picture_thumbnail=usuario["picture"]["thumbnail"],
        )
    return "usuarios cargados"