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
from app.models import Movimiento, Pokemon, Tipo
from app.repositories.errores import ErrorDatos
from app.repositories.texto import normalizar

MAXIMO_TIPOS = 2
NIVEL_MINIMO = 1
NIVEL_MAXIMO = 100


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


def _cargar_catalogo(session, modelo, ids, nombre):
    """Busca en la base de datos los elementos de un catálogo a partir de sus ids.

    Parámetros:
        session: sesión abierta.
        modelo: Tipo o Movimiento.
        ids: lista de ids elegidos en el formulario.
        nombre: "tipo" o "movimiento" (para el mensaje).

    Devuelve:
        Lista de objetos encontrados (una sola consulta con IN).

    Lanza:
        ErrorDatos si alguno de los ids ya no existe (p. ej. lo borró otro usuario).
    """
    ids = set(ids)
    elementos = list(session.scalars(select(modelo).where(modelo.id.in_(ids))))
    if len(elementos) != len(ids):
        raise ErrorDatos(f"Algún {nombre} elegido ya no existe. Cierra el formulario y vuelve a abrirlo.")
    return elementos


def _comprobar_relaciones(session, pokemon_id, tipos_ids, movimientos_ids, evoluciona_de_id, nivel_evolucion):
    """Comprueba las reglas de negocio de tipos, movimientos y evolución.

    Reglas (docs/requisitos.md): 1 o 2 tipos, al menos 1 movimiento, no puede
    evolucionar de sí mismo ni crear un ciclo (A evoluciona de B y B de A),
    y el nivel solo tiene sentido si hay preevolución.

    Parámetros:
        session: sesión abierta.
        pokemon_id: id del Pokémon que se edita, o None si es nuevo.
        tipos_ids, movimientos_ids: listas de ids elegidos.
        evoluciona_de_id: id de la preevolución, o None.
        nivel_evolucion: nivel al que evoluciona, o None.

    Lanza:
        ErrorDatos con el primer problema encontrado.
    """
    if not 1 <= len(set(tipos_ids)) <= MAXIMO_TIPOS:
        raise ErrorDatos("Un Pokémon debe tener uno o dos tipos.")
    if not movimientos_ids:
        raise ErrorDatos("Un Pokémon debe tener al menos un movimiento.")
    if evoluciona_de_id is None:
        if nivel_evolucion is not None:
            raise ErrorDatos("El nivel de evolución solo se indica si el Pokémon evoluciona de otro.")
        return
    if nivel_evolucion is not None and not NIVEL_MINIMO <= nivel_evolucion <= NIVEL_MAXIMO:
        raise ErrorDatos(f"El nivel de evolución debe estar entre {NIVEL_MINIMO} y {NIVEL_MAXIMO}.")
    if evoluciona_de_id == pokemon_id:
        raise ErrorDatos("Un Pokémon no puede evolucionar de sí mismo.")
    # Subimos por la cadena de preevoluciones: si llegamos al Pokémon que se
    # edita, habría un ciclo (p. ej. Bulbasaur ← Ivysaur ← Bulbasaur).
    actual = session.get(Pokemon, evoluciona_de_id)
    if actual is None:
        raise ErrorDatos("La preevolución elegida ya no existe.")
    while actual is not None:
        if pokemon_id is not None and actual.id == pokemon_id:
            raise ErrorDatos("Esa evolución crearía un ciclo: un Pokémon acabaría evolucionando de sí mismo.")
        actual = actual.evoluciona_de


def _asignar_relaciones(session, pokemon, tipos_ids, movimientos_ids, evoluciona_de_id, nivel_evolucion):
    """Guarda en el Pokémon sus tipos, movimientos y evolución.

    Al asignar las listas, SQLAlchemy escribe las filas de las tablas
    intermedias pokemon_tipo y pokemon_movimiento (borra las que sobran e
    inserta las nuevas) al hacer commit.

    Parámetros:
        session: sesión abierta.
        pokemon: el objeto Pokemon (nuevo o cargado en esta sesión).
        tipos_ids, movimientos_ids, evoluciona_de_id, nivel_evolucion: valores elegidos.
    """
    pokemon.tipos = _cargar_catalogo(session, Tipo, tipos_ids, "tipo")
    pokemon.movimientos = _cargar_catalogo(session, Movimiento, movimientos_ids, "movimiento")
    pokemon.evoluciona_de_id = evoluciona_de_id
    pokemon.nivel_evolucion = nivel_evolucion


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


def crear(nombre, ataque, defensa, generacion_id, tipos_ids, movimientos_ids,
          imagen_url=None, shiny=False, evoluciona_de_id=None, nivel_evolucion=None):
    """Da de alta un Pokémon nuevo con sus tipos, movimientos y evolución.

    Parámetros:
        nombre: nombre de la especie (único).
        ataque: valor base de ataque.
        defensa: valor base de defensa.
        generacion_id: id de la generación (obligatorio).
        tipos_ids: lista con los ids de sus tipos (1 o 2).
        movimientos_ids: lista con los ids de sus movimientos (al menos 1).
        imagen_url: URL de la imagen (opcional).
        shiny: True si es shiny.
        evoluciona_de_id: id del Pokémon del que evoluciona (opcional).
        nivel_evolucion: nivel al que evoluciona (opcional, solo si hay preevolución).

    Devuelve:
        El Pokemon creado, con sus relaciones cargadas.

    Lanza:
        ErrorDatos si el nombre ya existe, se incumple una regla o la base de
        datos rechaza los datos.
    """
    with SessionLocal() as session:
        _comprobar_nombre_libre(session, nombre)
        _comprobar_relaciones(session, None, tipos_ids, movimientos_ids, evoluciona_de_id, nivel_evolucion)
        pokemon = Pokemon(
            nombre=nombre,
            ataque=ataque,
            defensa=defensa,
            generacion_id=generacion_id,
            imagen_url=imagen_url,
            shiny=shiny,
        )
        _asignar_relaciones(session, pokemon, tipos_ids, movimientos_ids, evoluciona_de_id, nivel_evolucion)
        session.add(pokemon)
        try:
            session.commit()
        except IntegrityError:
            session.rollback()
            raise ErrorDatos("No se ha podido guardar el Pokémon: revisa los datos (¿existe la generación?).")
        nuevo_id = pokemon.id
    return obtener(nuevo_id)


def actualizar(pokemon_id, nombre, ataque, defensa, generacion_id, tipos_ids, movimientos_ids,
               imagen_url=None, shiny=False, evoluciona_de_id=None, nivel_evolucion=None):
    """Modifica los datos de un Pokémon existente, incluidos tipos, movimientos y evolución.

    Parámetros:
        pokemon_id: id del Pokémon que se modifica.
        resto: nuevos valores (mismo significado que en crear()).

    Devuelve:
        El Pokemon modificado, con sus relaciones cargadas.

    Lanza:
        ErrorDatos si no existe, si el nombre lo usa otro Pokémon, se incumple
        una regla o la base de datos rechaza los datos.
    """
    with SessionLocal() as session:
        pokemon = session.get(Pokemon, pokemon_id)
        if pokemon is None:
            raise ErrorDatos("El Pokémon que intentas modificar ya no existe.")
        _comprobar_nombre_libre(session, nombre, excluir_id=pokemon_id)
        _comprobar_relaciones(session, pokemon_id, tipos_ids, movimientos_ids, evoluciona_de_id, nivel_evolucion)
        pokemon.nombre = nombre
        pokemon.ataque = ataque
        pokemon.defensa = defensa
        pokemon.generacion_id = generacion_id
        pokemon.imagen_url = imagen_url
        pokemon.shiny = shiny
        _asignar_relaciones(session, pokemon, tipos_ids, movimientos_ids, evoluciona_de_id, nivel_evolucion)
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
