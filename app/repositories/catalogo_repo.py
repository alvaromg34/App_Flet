"""Repositorio de catálogos (generación, tipo y movimiento).

Las vistas indican el catálogo por su nombre ("generacion", "tipo" o
"movimiento"), así no necesitan importar los modelos. Los tres catálogos
tienen la misma forma (id y nombre), por eso un solo repositorio sirve para
todos.
"""

from sqlalchemy import func, select
from sqlalchemy.exc import IntegrityError

from app.database import SessionLocal
from app.models import Generacion, Movimiento, Pokemon, Tipo, pokemon_movimiento, pokemon_tipo
from app.repositories.errores import ErrorDatos
from app.repositories.texto import normalizar

CATALOGOS = {"generacion": Generacion, "tipo": Tipo, "movimiento": Movimiento}

# Nombre de cada catálogo para los mensajes al usuario
NOMBRES = {"generacion": "generación", "tipo": "tipo", "movimiento": "movimiento"}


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


def _limpiar_nombre(catalogo, nombre):
    """Quita espacios sobrantes y comprueba que el nombre no esté vacío.

    Parámetros:
        catalogo: nombre del catálogo (para el mensaje).
        nombre: texto escrito por el usuario.

    Devuelve:
        El nombre sin espacios al principio ni al final.
    """
    nombre = (nombre or "").strip()
    if not nombre:
        raise ErrorDatos("El nombre no puede estar vacío.")
    return nombre


def _comprobar_nombre_libre(session, catalogo, nombre, excluir_id=None):
    """Lanza ErrorDatos si ya existe otro elemento del catálogo con ese nombre.

    La comparación no distingue mayúsculas, tildes ni espacios dobles
    (ver normalizar), para que no convivan «Psíquico» y «psiquico».
    Los catálogos son pequeños, así que se comparan en Python.

    Parámetros:
        session: sesión abierta.
        catalogo: nombre del catálogo.
        nombre: nombre que se quiere guardar.
        excluir_id: id del elemento que se está editando (puede conservar su nombre).
    """
    modelo = _modelo(catalogo)
    buscado = normalizar(nombre)
    for elemento_id, existente in session.execute(select(modelo.id, modelo.nombre)):
        if elemento_id != excluir_id and normalizar(existente) == buscado:
            raise ErrorDatos(f"Ya existe «{existente}» en {NOMBRES[catalogo]}.")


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


def listar_con_usos(catalogo):
    """Devuelve cada elemento del catálogo junto con cuántos Pokémon lo usan.

    Se hace en UNA sola consulta (LEFT JOIN + GROUP BY), en lugar de una
    consulta de conteo por cada fila de la tabla.

    Parámetros:
        catalogo: "generacion", "tipo" o "movimiento".

    Devuelve:
        Lista de tuplas (elemento, número de Pokémon que lo usan).
    """
    modelo = _modelo(catalogo)
    if catalogo == "generacion":
        contador = func.count(Pokemon.id)
        consulta = select(modelo, contador).outerjoin(Pokemon, Pokemon.generacion_id == modelo.id)
        orden = modelo.id
    elif catalogo == "tipo":
        contador = func.count(pokemon_tipo.c.pokemon_id)
        consulta = select(modelo, contador).outerjoin(pokemon_tipo, pokemon_tipo.c.tipo_id == modelo.id)
        orden = modelo.nombre
    else:
        contador = func.count(pokemon_movimiento.c.pokemon_id)
        consulta = select(modelo, contador).outerjoin(pokemon_movimiento, pokemon_movimiento.c.movimiento_id == modelo.id)
        orden = modelo.nombre
    with SessionLocal() as session:
        return [(fila[0], fila[1]) for fila in session.execute(consulta.group_by(modelo.id).order_by(orden))]


def contar_usos(catalogo, elemento_id):
    """Cuenta cuántos Pokémon usan un elemento del catálogo.

    Parámetros:
        catalogo: "generacion", "tipo" o "movimiento".
        elemento_id: id del elemento.

    Devuelve:
        Número de Pokémon que lo usan.
    """
    _modelo(catalogo)
    with SessionLocal() as session:
        if catalogo == "generacion":
            consulta = select(func.count()).select_from(Pokemon).where(Pokemon.generacion_id == elemento_id)
        elif catalogo == "tipo":
            consulta = select(func.count()).select_from(pokemon_tipo).where(pokemon_tipo.c.tipo_id == elemento_id)
        else:
            consulta = select(func.count()).select_from(pokemon_movimiento).where(
                pokemon_movimiento.c.movimiento_id == elemento_id
            )
        return session.scalar(consulta)


def crear(catalogo, nombre):
    """Añade un elemento nuevo al catálogo.

    Parámetros:
        catalogo: "generacion", "tipo" o "movimiento".
        nombre: nombre del elemento (único dentro del catálogo).

    Devuelve:
        El objeto creado.

    Lanza:
        ErrorDatos si el nombre está vacío o ya existe.
    """
    modelo = _modelo(catalogo)
    nombre = _limpiar_nombre(catalogo, nombre)
    with SessionLocal() as session:
        _comprobar_nombre_libre(session, catalogo, nombre)
        elemento = modelo(nombre=nombre)
        session.add(elemento)
        try:
            session.commit()
        except IntegrityError:
            session.rollback()
            raise ErrorDatos("No se ha podido guardar: revisa los datos.")
        session.refresh(elemento)
        return elemento


def actualizar(catalogo, elemento_id, nombre):
    """Cambia el nombre de un elemento del catálogo.

    Parámetros:
        catalogo: "generacion", "tipo" o "movimiento".
        elemento_id: id del elemento.
        nombre: nuevo nombre.

    Devuelve:
        El objeto modificado.

    Lanza:
        ErrorDatos si no existe, el nombre está vacío o lo usa otro elemento.
    """
    modelo = _modelo(catalogo)
    nombre = _limpiar_nombre(catalogo, nombre)
    with SessionLocal() as session:
        elemento = session.get(modelo, elemento_id)
        if elemento is None:
            raise ErrorDatos("El elemento que intentas modificar ya no existe.")
        _comprobar_nombre_libre(session, catalogo, nombre, excluir_id=elemento_id)
        elemento.nombre = nombre
        try:
            session.commit()
        except IntegrityError:
            session.rollback()
            raise ErrorDatos("No se han podido guardar los cambios.")
        session.refresh(elemento)
        return elemento


def borrar(catalogo, elemento_id):
    """Borra un elemento del catálogo si ningún Pokémon lo usa.

    Se comprueba antes para dar un mensaje claro; además, la base de datos lo
    impide por su cuenta (ON DELETE RESTRICT) como red de seguridad.

    Parámetros:
        catalogo: "generacion", "tipo" o "movimiento".
        elemento_id: id del elemento.

    Devuelve:
        El nombre del elemento borrado.

    Lanza:
        ErrorDatos si no existe o está en uso.
    """
    modelo = _modelo(catalogo)
    usos = contar_usos(catalogo, elemento_id)
    with SessionLocal() as session:
        elemento = session.get(modelo, elemento_id)
        if elemento is None:
            raise ErrorDatos("El elemento que intentas borrar ya no existe.")
        nombre = elemento.nombre
        if usos > 0:
            texto = "1 Pokémon lo usa" if usos == 1 else f"{usos} Pokémon lo usan"
            raise ErrorDatos(f"No se puede borrar «{nombre}»: {texto}.")
        session.delete(elemento)
        try:
            session.commit()
        except IntegrityError:
            session.rollback()
            raise ErrorDatos(f"No se puede borrar «{nombre}»: está en uso.")
    return nombre
