"""Prueba por consola del repositorio de Pokémon (fase 4, paso 1).

Usa su propia base de datos (prueba_repo.db), que se borra al empezar.

Uso, desde la raíz del proyecto:
    python -m scripts.probar_repo
"""

import os

BD_PRUEBA = "prueba_repo.db"
if os.path.exists(BD_PRUEBA):
    os.remove(BD_PRUEBA)
os.environ["DATABASE_URL"] = f"sqlite:///{BD_PRUEBA}"
os.environ["ECHO_SQL"] = "false"  # aquí interesa ver los resultados, no el SQL

from app.database import SessionLocal, crear_tablas  # noqa: E402
from app.models import Generacion  # noqa: E402
from app.repositories import pokemon_repo  # noqa: E402
from app.repositories.errores import ErrorDatos  # noqa: E402


def comprobar(descripcion, condicion):
    """Imprime OK o FALLO según se cumpla la condición.

    Parámetros:
        descripcion: qué se está comprobando.
        condicion: True si el resultado es el esperado.
    """
    print(("OK    " if condicion else "FALLO ") + descripcion)


def main():
    """Prueba cada operación del repositorio, incluidos los casos de error."""
    crear_tablas()
    with SessionLocal() as session:          # en la fase 4 todavía no hay seed
        generacion = Generacion(nombre="Generación I")
        session.add(generacion)
        session.commit()
        gen1_id = generacion.id

    pikachu = pokemon_repo.crear("Pikachu", 55, 40, gen1_id)
    comprobar("crear devuelve el Pokémon con su generación cargada", pikachu.generacion.nombre == "Generación I")
    pokemon_repo.crear("Bulbasaur", 49, 49, gen1_id, shiny=True)

    nombres = [p.nombre for p in pokemon_repo.listar()]
    comprobar(f"listar ordena por nombre: {nombres}", nombres == ["Bulbasaur", "Pikachu"])

    try:
        pokemon_repo.crear("Pikachu", 1, 1, gen1_id)
        comprobar("un nombre repetido debe dar error", False)
    except ErrorDatos as error:
        comprobar(f"nombre repetido → {error}", True)

    try:
        pokemon_repo.crear("Mew", 1, 1, 999)
        comprobar("una generación inexistente debe dar error", False)
    except ErrorDatos as error:
        comprobar(f"generación inexistente → {error}", True)

    editado = pokemon_repo.actualizar(pikachu.id, "Pikachu", 60, 45, gen1_id)
    comprobar("actualizar cambia el ataque a 60", editado.ataque == 60)

    try:
        pokemon_repo.actualizar(pikachu.id, "Bulbasaur", 60, 45, gen1_id)
        comprobar("renombrar a un nombre ocupado debe dar error", False)
    except ErrorDatos as error:
        comprobar(f"renombrar a un nombre ocupado → {error}", True)

    nombre = pokemon_repo.borrar(pikachu.id)
    comprobar(f"borrar devuelve el nombre ({nombre}) y ya no existe", pokemon_repo.obtener(pikachu.id) is None)

    try:
        pokemon_repo.borrar(pikachu.id)
        comprobar("borrar dos veces debe dar error", False)
    except ErrorDatos as error:
        comprobar(f"borrar uno que no existe → {error}", True)


if __name__ == "__main__":
    main()
