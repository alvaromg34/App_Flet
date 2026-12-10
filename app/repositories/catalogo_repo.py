"""Repositorio de catálogos (generación, tipo y movimiento).

Las vistas indican el catálogo por su nombre ("generacion", "tipo" o
"movimiento"), así no necesitan importar los modelos. En la fase 5 se
añadirán aquí crear, modificar y borrar con el mismo patrón.
"""

from sqlalchemy import select

from app.database import SessionLocal
from app.models import Generacion, Movimiento, Tipo
from app.repositories.errores import ErrorDatos

CATALOGOS = {"generacion": Generacion, "tipo": Tipo, "movimiento": Movimiento}


def _modelo(catalogo):
    """Devuelve la clase del modelo que corresponde al nombre del catálogo.

    Parámetros:
        catalogo: "generacion", "tipo" o "movimiento".

    Lanza:
        ErrorDatos si el nombre no corresponde a ningún catálogo.
    """
    if catalogo not in CATALOGOS:
        raise ErrorDatos(f"Catálogo desconocido: {catalogo}")
    return CATALOGOS[catalogo]


def listar(catalogo):
    """Devuelve todos los elementos de un catálogo.

    Las generaciones se ordenan por id (orden de creación: I, II, III...);
    el resto, por nombre.

    Parámetros:
        catalogo: "generacion", "tipo" o "movimiento".

    Devuelve:
        Lista de objetos del catálogo.
    """
    modelo = _modelo(catalogo)
    orden = modelo.id if modelo is Generacion else modelo.nombre
    with SessionLocal() as session:
        return list(session.scalars(select(modelo).order_by(orden)))
