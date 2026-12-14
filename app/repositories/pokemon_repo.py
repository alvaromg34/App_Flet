"""Repositorio de Pokémon: crear, consultar, modificar y borrar especies.

Cada función abre su propia sesión, hace su trabajo y la cierra. Los objetos
que devuelve llevan ya cargadas sus relaciones (generación, tipos,
movimientos y preevolución), para que la vista pueda usarlas con la sesión
cerrada sin provocar DetachedInstanceError ni una consulta por cada fila.
"""

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import selectinload

from app.database import SessionLocal
from app.models import Pokemon
from app.repositories.errores import ErrorDatos
from app.repositories.texto import normalizar


def _consulta_completa():
    """Devuelve un SELECT de Pokemon que carga también todas sus relaciones.

    selectinload hace una consulta extra por relación para TODOS los Pokémon a
    la vez (no una por fila).
    """
    return select(Pokemon).options(
        selectinload(Pokemon.generacion),
        selectinload(Pokemon.tipos),
        selectinload(Pokemon.movimientos),
        selectinload(Pokemon.evoluciona_de),
    )


def _comprobar_nombre_libre(session, nombre, excluir_id=None):
    """Lanza ErrorDatos si ya existe otro Pokémon con ese nombre.

    Parámetros:
        session: sesión abierta.
        nombre: nombre que se quiere guardar.
        excluir_id: id del Pokémon que se está editando (puede conservar su nombre).

    No distingue mayúsculas, tildes ni espacios dobles («pikachu» = «Pikachu»).
    """
    buscado = normalizar(nombre)
    for pokemon_id, existente in session.execute(select(Pokemon.id, Pokemon.nombre)):
        if pokemon_id != excluir_id and normalizar(existente) == buscado:
            raise ErrorDatos(f"Ya existe un Pokémon llamado «{existente}».")


def listar():
    """Devuelve todos los Pokémon ordenados por nombre, con sus relaciones cargadas.

    Devuelve:
        Lista de objetos Pokemon (vacía si no hay ninguno).
    """
    with SessionLocal() as session:
        return list(session.scalars(_consulta_completa().order_by(Pokemon.nombre)))


def obtener(pokemon_id):
    """Busca un Pokémon por su id.

    Parámetros:
        pokemon_id: id del Pokémon.

    Devuelve:
        El objeto Pokemon con sus relaciones cargadas, o None si no existe.
    """
    with SessionLocal() as session:
        return session.scalar(_consulta_completa().where(Pokemon.id == pokemon_id))


def crear(nombre, ataque, defensa, generacion_id, imagen_url=None, shiny=False):
    """Da de alta un Pokémon nuevo.

    Los tipos, los movimientos y la evolución se añadirán al formulario en la fase 5.

    Parámetros:
        nombre: nombre de la especie (único).
        ataque: valor base de ataque.
        defensa: valor base de defensa.
        generacion_id: id de la generación (obligatorio).
        imagen_url: URL de la imagen (opcional).
        shiny: True si es shiny.

    Devuelve:
        El Pokemon creado, con sus relaciones cargadas.

    Lanza:
        ErrorDatos si el nombre ya existe o la base de datos rechaza los datos.
    """
    with SessionLocal() as session:
        _comprobar_nombre_libre(session, nombre)
        pokemon = Pokemon(
            nombre=nombre,
            ataque=ataque,
            defensa=defensa,
            generacion_id=generacion_id,
            imagen_url=imagen_url,
            shiny=shiny,
        )
        session.add(pokemon)
        try:
            session.commit()
        except IntegrityError:
            session.rollback()
            raise ErrorDatos("No se ha podido guardar el Pokémon: revisa los datos (¿existe la generación?).")
        nuevo_id = pokemon.id
    return obtener(nuevo_id)


def actualizar(pokemon_id, nombre, ataque, defensa, generacion_id, imagen_url=None, shiny=False):
    """Modifica los datos de un Pokémon existente.

    Parámetros:
        pokemon_id: id del Pokémon que se modifica.
        nombre, ataque, defensa, generacion_id, imagen_url, shiny: nuevos valores
            (mismo significado que en crear()).

    Devuelve:
        El Pokemon modificado, con sus relaciones cargadas.

    Lanza:
        ErrorDatos si no existe, si el nombre lo usa otro Pokémon o la base de
        datos rechaza los datos.
    """
    with SessionLocal() as session:
        pokemon = session.get(Pokemon, pokemon_id)
        if pokemon is None:
            raise ErrorDatos("El Pokémon que intentas modificar ya no existe.")
        _comprobar_nombre_libre(session, nombre, excluir_id=pokemon_id)
        pokemon.nombre = nombre
        pokemon.ataque = ataque
        pokemon.defensa = defensa
        pokemon.generacion_id = generacion_id
        pokemon.imagen_url = imagen_url
        pokemon.shiny = shiny
        try:
            session.commit()
        except IntegrityError:
            session.rollback()
            raise ErrorDatos("No se han podido guardar los cambios: revisa los datos.")
    return obtener(pokemon_id)


def borrar(pokemon_id):
    """Borra un Pokémon.

    Sus filas en las tablas intermedias se borran con él y sus evoluciones
    quedan sin preevolución (ver docs/modelo_datos.md).

    Parámetros:
        pokemon_id: id del Pokémon que se borra.

    Devuelve:
        El nombre del Pokémon borrado (para el mensaje de confirmación).

    Lanza:
        ErrorDatos si no existe o la base de datos no permite borrarlo.
    """
    with SessionLocal() as session:
        pokemon = session.get(Pokemon, pokemon_id)
        if pokemon is None:
            raise ErrorDatos("El Pokémon que intentas borrar ya no existe.")
        nombre = pokemon.nombre
        session.delete(pokemon)
        try:
            session.commit()
        except IntegrityError:
            session.rollback()
            raise ErrorDatos(f"No se ha podido borrar «{nombre}».")
    return nombre
