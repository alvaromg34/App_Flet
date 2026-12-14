"""Datos iniciales del proyecto (RF6): catálogos y Pokémon de ejemplo.

Es idempotente: se puede ejecutar todas las veces que se quiera sin duplicar
nada, porque antes de crear cada registro comprueba si ya existe por su nombre.
La comparación no distingue mayúsculas ni tildes (igual que los repositorios):
si alguien renombró «Fuego» a «fuego», no se crea otro «Fuego».

Lo usan el script scripts/seed.py y el botón «Inicializar datos» de Catálogos.
"""

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from app.database import SessionLocal, crear_tablas
from app.models import Generacion, Movimiento, Pokemon, Tipo
from app.repositories.errores import ErrorDatos
from app.repositories.texto import normalizar

GENERACIONES = [f"Generación {n}" for n in ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"]]

TIPOS = [
    "Normal", "Fuego", "Agua", "Planta", "Eléctrico", "Hielo", "Lucha", "Veneno", "Tierra",
    "Volador", "Psíquico", "Bicho", "Roca", "Fantasma", "Dragón", "Siniestro", "Acero", "Hada",
]

MOVIMIENTOS = [
    "Placaje", "Arañazo", "Ataque Rápido", "Ascuas", "Lanzallamas", "Pistola Agua",
    "Hidrobomba", "Látigo Cepa", "Rayo Solar", "Impactrueno", "Rayo", "Vuelo",
]

SPRITE = "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/{}.png"

# nombre, número en la Pokédex (para la imagen), generación, tipos, movimientos,
# ataque, defensa, shiny, evoluciona de, nivel de evolución.
# El orden importa: la preevolución tiene que aparecer antes que su evolución.
POKEMON = [
    ("Bulbasaur", 1, "Generación I", ["Planta", "Veneno"], ["Placaje", "Látigo Cepa"], 49, 49, False, None, None),
    ("Ivysaur", 2, "Generación I", ["Planta", "Veneno"], ["Látigo Cepa", "Rayo Solar"], 62, 63, False, "Bulbasaur", 16),
    ("Charmander", 4, "Generación I", ["Fuego"], ["Arañazo", "Ascuas"], 52, 43, False, None, None),
    ("Charmeleon", 5, "Generación I", ["Fuego"], ["Ascuas", "Lanzallamas"], 64, 58, False, "Charmander", 16),
    ("Charizard", 6, "Generación I", ["Fuego", "Volador"], ["Lanzallamas", "Vuelo"], 84, 78, True, "Charmeleon", 36),
    ("Squirtle", 7, "Generación I", ["Agua"], ["Placaje", "Pistola Agua"], 48, 65, False, None, None),
    ("Pikachu", 25, "Generación I", ["Eléctrico"], ["Ataque Rápido", "Impactrueno"], 55, 40, False, None, None),
]


def _buscar(session, modelo, nombre):
    """Devuelve el objeto de `modelo` con ese nombre, o None si no existe.

    No distingue mayúsculas, tildes ni espacios dobles (ver normalizar).
    Las tablas son pequeñas, así que se comparan en Python.

    Parámetros:
        session: sesión abierta.
        modelo: clase del modelo (Generacion, Tipo, Movimiento o Pokemon).
        nombre: nombre que se busca.
    """
    buscado = normalizar(nombre)
    for objeto in session.scalars(select(modelo)):
        if normalizar(objeto.nombre) == buscado:
            return objeto
    return None


def _obtener_o_crear(session, modelo, nombre):
    """Devuelve el registro con ese nombre; si no existe, lo crea.

    Parámetros:
        session: sesión abierta.
        modelo: clase del catálogo.
        nombre: nombre del elemento.

    Devuelve:
        Una tupla (objeto, True si se ha creado ahora).
    """
    objeto = _buscar(session, modelo, nombre)
    if objeto is not None:
        return objeto, False
    objeto = modelo(nombre=nombre)
    session.add(objeto)
    return objeto, True


def _cargar(session, creados):
    """Añade a la sesión los catálogos y Pokémon que falten y los va contando.

    Parámetros:
        session: sesión abierta (el commit lo hace quien llama).
        creados: diccionario de contadores que se va rellenando.
    """
    for modelo, nombres, clave in [
        (Generacion, GENERACIONES, "generaciones"),
        (Tipo, TIPOS, "tipos"),
        (Movimiento, MOVIMIENTOS, "movimientos"),
    ]:
        for nombre in nombres:
            if _obtener_o_crear(session, modelo, nombre)[1]:
                creados[clave] += 1
    session.flush()  # para que los catálogos nuevos se encuentren en las búsquedas siguientes

    for nombre, numero, gen, tipos, movs, ataque, defensa, shiny, preevolucion, nivel in POKEMON:
        if _buscar(session, Pokemon, nombre) is not None:
            continue
        session.add(Pokemon(
            nombre=nombre,
            imagen_url=SPRITE.format(numero),
            ataque=ataque,
            defensa=defensa,
            shiny=shiny,
            generacion=_buscar(session, Generacion, gen),
            tipos=[_buscar(session, Tipo, t) for t in tipos],
            movimientos=[_buscar(session, Movimiento, m) for m in movs],
            evoluciona_de=_buscar(session, Pokemon, preevolucion) if preevolucion else None,
            nivel_evolucion=nivel,
        ))
        session.flush()  # así la siguiente evolución ya encuentra a su preevolución
        creados["pokemon"] += 1


def inicializar_datos():
    """Crea las tablas y carga los catálogos y los Pokémon de ejemplo que falten.

    Todo va en una sola transacción: o se carga todo lo que falta o nada.

    Devuelve:
        Diccionario con cuántos registros de cada tipo se han creado
        (todo a 0 si ya estaban cargados).

    Lanza:
        ErrorDatos si la base de datos rechaza los datos (no se guarda nada).
    """
    crear_tablas()
    creados = {"generaciones": 0, "tipos": 0, "movimientos": 0, "pokemon": 0}
    with SessionLocal() as session:
        try:
            _cargar(session, creados)
            session.commit()
        except IntegrityError:
            session.rollback()
            raise ErrorDatos("No se han podido cargar los datos iniciales: la base de datos los ha rechazado.")
    return creados
