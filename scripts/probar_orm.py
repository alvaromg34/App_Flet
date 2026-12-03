"""Pruebas del ORM por consola (fase 2).

Crea las tablas en una base de datos de PRUEBA (prueba_orm.db, no pokemon.db),
inserta registros de cada tabla, comprueba las relaciones en los dos sentidos,
hace consultas, actualiza, borra y repite los experimentos de las trampas
habituales (RESTRICT con la lista sin cargar y cargada, commit olvidado,
DetachedInstanceError y SET NULL al borrar una preevolución).

Antes de cada operación se imprime el SQL que escribiríamos a mano, para
compararlo con el que genera SQLAlchemy (echo=True).

Uso, desde la raíz del proyecto y con el entorno virtual activado:
    python -m scripts.probar_orm
"""

import os

# Base de datos aparte para no tocar pokemon.db. Se borra al empezar para
# partir siempre de cero. Tiene que ir ANTES de importar app.database,
# que es donde se crea el engine.
BD_PRUEBA = "prueba_orm.db"
if os.path.exists(BD_PRUEBA):
    os.remove(BD_PRUEBA)
os.environ["DATABASE_URL"] = f"sqlite:///{BD_PRUEBA}"

from sqlalchemy import func, select  # noqa: E402
from sqlalchemy.exc import IntegrityError  # noqa: E402
from sqlalchemy.orm.exc import DetachedInstanceError  # noqa: E402

from app.database import SessionLocal, crear_tablas  # noqa: E402
from app.models import Generacion, Movimiento, Pokemon, Tipo, Usuario, pokemon_tipo  # noqa: E402


def a_mano(sql):
    """Imprime el SQL que escribiríamos a mano para la operación siguiente.

    Parámetros:
        sql: sentencia SQL escrita a mano, para compararla con la del echo.
    """
    print("\n>>> SQL a mano:", sql)


def titulo(texto):
    """Imprime un separador para distinguir cada parte entre el SQL del echo.

    Parámetros:
        texto: título de la sección.
    """
    print("\n" + "=" * 70)
    print(texto)
    print("=" * 70)


def buscar_por_nombre(session, modelo, nombre):
    """Busca un objeto por su nombre.

    No usamos session.get(modelo, id) porque el ORM decide el orden de los
    INSERT según las dependencias, así que no conviene suponer los id.

    Parámetros:
        session: sesión abierta con la que se hace la consulta.
        modelo: clase del modelo (Pokemon, Tipo, Generacion...).
        nombre: valor exacto de la columna nombre.

    Devuelve:
        El objeto encontrado, o None si no existe.
    """
    return session.scalars(select(modelo).where(modelo.nombre == nombre)).first()


def insertar_datos():
    """Inserta un usuario, catálogos y la línea evolutiva de Charmander más Pikachu."""
    titulo("2. INSERTAR")
    with SessionLocal() as session:
        gen1 = Generacion(nombre="Generación I")
        fuego = Tipo(nombre="Fuego")
        volador = Tipo(nombre="Volador")
        electrico = Tipo(nombre="Eléctrico")
        ascuas = Movimiento(nombre="Ascuas")
        arañazo = Movimiento(nombre="Arañazo")
        impactrueno = Movimiento(nombre="Impactrueno")

        charmander = Pokemon(
            nombre="Charmander",
            imagen_url="https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/4.png",
            ataque=52,
            defensa=43,
            generacion=gen1,                  # objeto, no id: el ORM pone generacion_id
            tipos=[fuego],                    # N:M → filas en pokemon_tipo
            movimientos=[ascuas, arañazo],
        )
        charmeleon = Pokemon(
            nombre="Charmeleon",
            ataque=64,
            defensa=58,
            generacion=gen1,
            tipos=[fuego],
            movimientos=[ascuas],
            evoluciona_de=charmander,         # autorrelación: el ORM pone evoluciona_de_id
            nivel_evolucion=16,
        )
        charizard = Pokemon(
            nombre="Charizard",
            ataque=84,
            defensa=78,
            shiny=True,
            generacion=gen1,
            tipos=[fuego, volador],           # dos tipos
            movimientos=[ascuas, arañazo],
            evoluciona_de=charmeleon,
            nivel_evolucion=36,
        )
        pikachu = Pokemon(
            nombre="Pikachu",
            ataque=55,
            defensa=40,
            generacion=gen1,
            tipos=[electrico],
            movimientos=[impactrueno],
        )
        admin = Usuario(
            username="admin",
            nombre="Administrador",
            password_hash="NO-ES-UN-HASH-solo-pruebas-fase2",  # el hash real llega en la fase 7
            rol="admin",
        )

        # Basta con añadir los Pokémon: sus catálogos se guardan con ellos (cascade save-update)
        session.add_all([charmander, charmeleon, charizard, pikachu, admin])
        session.commit()
        print("\nInsertados:", charmander, charmeleon, charizard, pikachu, admin)


def comprobar_relaciones():
    """Navega por las relaciones en los dos sentidos, incluida la evolución."""
    titulo("3. RELACIONES EN LOS DOS SENTIDOS")
    with SessionLocal() as session:
        charizard = buscar_por_nombre(session, Pokemon, "Charizard")
        print("\nPokémon → catálogos")
        print("  Generación de Charizard:", charizard.generacion.nombre)
        print("  Tipos de Charizard:", [t.nombre for t in charizard.tipos])
        print("  Movimientos de Charizard:", [m.nombre for m in charizard.movimientos])

        print("\nCatálogo → Pokémon")
        fuego = buscar_por_nombre(session, Tipo, "Fuego")
        print("  Pokémon de tipo Fuego:", [p.nombre for p in fuego.pokemons])
        gen1 = buscar_por_nombre(session, Generacion, "Generación I")
        print("  Pokémon de la Generación I:", [p.nombre for p in gen1.pokemons])

        print("\nEvolución (autorrelación)")
        print(f"  Charizard evoluciona de {charizard.evoluciona_de.nombre} al nivel {charizard.nivel_evolucion}")
        charmander = buscar_por_nombre(session, Pokemon, "Charmander")
        print("  Charmander evoluciona en:", [p.nombre for p in charmander.evoluciones])
        pikachu = buscar_por_nombre(session, Pokemon, "Pikachu")
        print("  Pikachu evoluciona de:", pikachu.evoluciona_de, "(no tiene preevolución)")


def consultas():
    """Consultas de lectura: listar, buscar, filtrar con JOIN, combinar, paginar y contar."""
    titulo("4. CONSULTAS")
    with SessionLocal() as session:
        a_mano("SELECT * FROM pokemon ORDER BY nombre;")
        todos = session.scalars(select(Pokemon).order_by(Pokemon.nombre)).all()
        print("Todos por nombre:", [p.nombre for p in todos])

        a_mano("SELECT * FROM pokemon WHERE lower(nombre) LIKE '%char%';")
        encontrados = session.scalars(select(Pokemon).where(Pokemon.nombre.ilike("%char%"))).all()
        print("Buscar 'char':", [p.nombre for p in encontrados])

        a_mano("SELECT p.* FROM pokemon p JOIN generacion g ON g.id = p.generacion_id WHERE g.nombre = 'Generación I';")
        consulta = select(Pokemon).join(Pokemon.generacion).where(Generacion.nombre == "Generación I")
        print("Generación I (JOIN 1:N):", [p.nombre for p in session.scalars(consulta)])

        a_mano("SELECT p.* FROM pokemon p JOIN pokemon_tipo pt ON p.id = pt.pokemon_id "
               "JOIN tipo t ON t.id = pt.tipo_id WHERE t.nombre = 'Fuego';")
        consulta = select(Pokemon).join(Pokemon.tipos).where(Tipo.nombre == "Fuego")
        print("Tipo Fuego (JOIN N:M):", [p.nombre for p in session.scalars(consulta)])

        a_mano("SELECT * FROM pokemon WHERE shiny = 1;")
        consulta = select(Pokemon).where(Pokemon.shiny == True)  # noqa: E712 (así se escribe en SQLAlchemy)
        print("Solo shiny:", [p.nombre for p in session.scalars(consulta)])

        a_mano("... WHERE t.nombre = 'Fuego' ORDER BY p.ataque DESC LIMIT 2 OFFSET 0;")
        consulta = (
            select(Pokemon)
            .join(Pokemon.tipos)
            .where(Tipo.nombre == "Fuego")
            .order_by(Pokemon.ataque.desc())
            .limit(2)      # tamaño de página
            .offset(0)     # página 1 (la página 2 sería offset(2))
        )
        print("Fuego, más ataque primero, página 1 de 2 en 2:", [p.nombre for p in session.scalars(consulta)])

        a_mano("SELECT count(*) FROM pokemon;")
        total = session.scalar(select(func.count()).select_from(Pokemon))
        print("Total de Pokémon:", total)


def actualizar():
    """UPDATE de una columna y alta de una fila en una tabla intermedia (N:M)."""
    titulo("5. ACTUALIZAR")
    with SessionLocal() as session:
        pikachu = buscar_por_nombre(session, Pokemon, "Pikachu")
        ascuas = buscar_por_nombre(session, Movimiento, "Ascuas")

        a_mano("UPDATE pokemon SET ataque = 60 WHERE id = <id de Pikachu>;")
        pikachu.ataque = 60                  # basta con cambiar el atributo
        a_mano("INSERT INTO pokemon_movimiento (pokemon_id, movimiento_id) VALUES (<Pikachu>, <Ascuas>);")
        pikachu.movimientos.append(ascuas)   # añadir a la lista = fila nueva en la tabla intermedia
        session.commit()                     # aquí se lanzan el UPDATE y el INSERT
        print("Pikachu: ataque", pikachu.ataque, "· movimientos", [m.nombre for m in pikachu.movimientos])


def borrar():
    """DELETE de un Pokémon y de sus filas en las tablas intermedias.

    El ORM borra primero esas filas él mismo. El ON DELETE CASCADE de la base
    de datos es la red de seguridad por si alguien borra con SQL directo.
    """
    titulo("6. BORRAR")
    with SessionLocal() as session:
        a_mano("DELETE FROM pokemon WHERE nombre = 'Pikachu';  -- y sus filas de pokemon_tipo y pokemon_movimiento")
        session.delete(buscar_por_nombre(session, Pokemon, "Pikachu"))
        session.commit()
        print("¿Sigue Pikachu?", buscar_por_nombre(session, Pokemon, "Pikachu"))
        print("Filas en pokemon_tipo:", session.scalar(select(func.count()).select_from(pokemon_tipo)))


def experimentos():
    """Las trampas del cuaderno y las reglas de borrado, provocadas a propósito."""
    titulo("7. EXPERIMENTOS")

    print("\n--- a) Borrar un tipo en uso (ON DELETE RESTRICT)")
    with SessionLocal() as session:
        session.delete(buscar_por_nombre(session, Tipo, "Fuego"))
        try:
            session.commit()
            print("Se ha borrado (¡no debería!)")
        except IntegrityError as error:
            session.rollback()               # deshace la transacción fallida
            print("No se puede borrar Fuego:", error.orig)

    print("\n--- a2) Borrar un tipo en uso con su lista de Pokémon YA CARGADA")
    with SessionLocal() as session:
        fuego = buscar_por_nombre(session, Tipo, "Fuego")
        print("Pokémon de tipo Fuego cargados:", [p.nombre for p in fuego.pokemons])
        session.delete(fuego)
        try:
            session.commit()
            print("Se ha borrado (¡no debería!)")
        except IntegrityError as error:
            session.rollback()
            print("No se puede borrar Fuego:", error.orig, "(gracias a viewonly=True en Tipo.pokemons)")

    print("\n--- b) Olvidar el commit")
    with SessionLocal() as session:
        session.add(Pokemon(nombre="Bulbasaur", ataque=49, defensa=49,
                            generacion=buscar_por_nombre(session, Generacion, "Generación I")))
        print("Dentro de la sesión, ¿existe Bulbasaur?", buscar_por_nombre(session, Pokemon, "Bulbasaur"))
        # se sale del with SIN commit → ROLLBACK
    with SessionLocal() as session:
        print("En una sesión nueva, ¿existe Bulbasaur?", buscar_por_nombre(session, Pokemon, "Bulbasaur"))

    print("\n--- c) Usar una relación con la sesión cerrada (DetachedInstanceError)")
    with SessionLocal() as session:
        charmander = buscar_por_nombre(session, Pokemon, "Charmander")
        # charmander.tipos todavía no se ha cargado (carga perezosa)
    try:
        print([t.nombre for t in charmander.tipos])
    except DetachedInstanceError as error:
        print("Error:", error)
        print("Solución: usar la relación ANTES de que se cierre la sesión.")

    print("\n--- d) Borrar una preevolución (ON DELETE SET NULL)")
    with SessionLocal() as session:
        session.delete(buscar_por_nombre(session, Pokemon, "Charmander"))
        session.commit()
        charmeleon = buscar_por_nombre(session, Pokemon, "Charmeleon")
        print("Charmeleon sigue existiendo:", charmeleon, "· evoluciona de:", charmeleon.evoluciona_de)


def main():
    """Ejecuta las pruebas en orden."""
    titulo("1. CREAR TABLAS")
    crear_tablas()
    insertar_datos()
    comprobar_relaciones()
    consultas()
    actualizar()
    borrar()
    experimentos()


if __name__ == "__main__":
    main()
