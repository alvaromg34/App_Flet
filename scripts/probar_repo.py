"""Prueba por consola del repositorio de Pokémon (fase 4, ampliada en la fase 5).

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
from app.models import Generacion, Movimiento, Tipo  # noqa: E402
from app.repositories import pokemon_repo  # noqa: E402
from app.repositories.errores import ErrorDatos  # noqa: E402


def comprobar(descripcion, condicion):
    """Imprime OK o FALLO según se cumpla la condición.

    Parámetros:
        descripcion: qué se está comprobando.
        condicion: True si el resultado es el esperado.
    """
    print(("OK    " if condicion else "FALLO ") + descripcion)


def esperar_error(descripcion, funcion, *argumentos, **opciones):
    """Comprueba que una llamada al repositorio lance ErrorDatos.

    Parámetros:
        descripcion: qué caso se prueba.
        funcion: función del repositorio que se llama.
        argumentos, opciones: lo que se le pasa a la función.
    """
    try:
        funcion(*argumentos, **opciones)
        comprobar(descripcion + " (debía dar error)", False)
    except ErrorDatos as error:
        comprobar(f"{descripcion} → {error}", True)


def main():
    """Prueba cada operación del repositorio, incluidos los casos de error."""
    crear_tablas()
    with SessionLocal() as session:          # datos mínimos, sin usar el seed
        generacion = Generacion(nombre="Generación I")
        electrico, planta, veneno, fuego = (Tipo(nombre=n) for n in ["Eléctrico", "Planta", "Veneno", "Fuego"])
        impactrueno, placaje = Movimiento(nombre="Impactrueno"), Movimiento(nombre="Placaje")
        session.add_all([generacion, electrico, planta, veneno, fuego, impactrueno, placaje])
        session.commit()
        gen1_id = generacion.id
        electrico_id, planta_id, veneno_id, fuego_id = electrico.id, planta.id, veneno.id, fuego.id
        impactrueno_id, placaje_id = impactrueno.id, placaje.id

    pikachu = pokemon_repo.crear("Pikachu", 55, 40, gen1_id, [electrico_id], [impactrueno_id, placaje_id])
    comprobar("crear devuelve el Pokémon con su generación cargada", pikachu.generacion.nombre == "Generación I")
    comprobar("y con sus tipos y movimientos (tablas intermedias)",
              [t.nombre for t in pikachu.tipos] == ["Eléctrico"] and len(pikachu.movimientos) == 2)
    bulbasaur = pokemon_repo.crear("Bulbasaur", 49, 49, gen1_id, [planta_id, veneno_id], [placaje_id], shiny=True)

    nombres = [p.nombre for p in pokemon_repo.listar()]
    comprobar(f"listar ordena por nombre: {nombres}", nombres == ["Bulbasaur", "Pikachu"])

    esperar_error("nombre repetido", pokemon_repo.crear, "Pikachu", 1, 1, gen1_id, [electrico_id], [placaje_id])
    esperar_error("generación inexistente", pokemon_repo.crear, "Mew", 1, 1, 999, [electrico_id], [placaje_id])
    esperar_error("sin tipos", pokemon_repo.crear, "Mew", 1, 1, gen1_id, [], [placaje_id])
    esperar_error("tres tipos", pokemon_repo.crear, "Mew", 1, 1, gen1_id, [planta_id, veneno_id, fuego_id], [placaje_id])
    esperar_error("sin movimientos", pokemon_repo.crear, "Mew", 1, 1, gen1_id, [planta_id], [])
    esperar_error("un tipo que no existe", pokemon_repo.crear, "Mew", 1, 1, gen1_id, [999], [placaje_id])
    esperar_error("nivel sin preevolución", pokemon_repo.crear, "Mew", 1, 1, gen1_id, [planta_id], [placaje_id],
                  nivel_evolucion=16)

    ivysaur = pokemon_repo.crear("Ivysaur", 62, 63, gen1_id, [planta_id, veneno_id], [placaje_id],
                                 evoluciona_de_id=bulbasaur.id, nivel_evolucion=16)
    comprobar(f"Ivysaur evoluciona de {ivysaur.evoluciona_de.nombre} al nivel {ivysaur.nivel_evolucion}",
              ivysaur.evoluciona_de.nombre == "Bulbasaur" and ivysaur.nivel_evolucion == 16)
    esperar_error("nivel fuera de rango", pokemon_repo.crear, "Venusaur", 1, 1, gen1_id, [planta_id], [placaje_id],
                  evoluciona_de_id=ivysaur.id, nivel_evolucion=150)
    esperar_error("evolucionar de sí mismo", pokemon_repo.actualizar, bulbasaur.id, "Bulbasaur", 49, 49, gen1_id,
                  [planta_id], [placaje_id], evoluciona_de_id=bulbasaur.id)
    esperar_error("ciclo (Bulbasaur evoluciona de Ivysaur)", pokemon_repo.actualizar, bulbasaur.id, "Bulbasaur",
                  49, 49, gen1_id, [planta_id], [placaje_id], evoluciona_de_id=ivysaur.id)

    editado = pokemon_repo.actualizar(pikachu.id, "Pikachu", 60, 45, gen1_id, [electrico_id, fuego_id], [impactrueno_id])
    comprobar("actualizar cambia el ataque a 60", editado.ataque == 60)
    comprobar("y sustituye tipos y movimientos",
              sorted(t.nombre for t in editado.tipos) == ["Eléctrico", "Fuego"] and len(editado.movimientos) == 1)

    esperar_error("renombrar a un nombre ocupado", pokemon_repo.actualizar, pikachu.id, "bulbasaur", 60, 45, gen1_id,
                  [electrico_id], [impactrueno_id])

    nombre = pokemon_repo.borrar(bulbasaur.id)
    comprobar(f"borrar {nombre}: Ivysaur se queda sin preevolución (SET NULL)",
              pokemon_repo.obtener(ivysaur.id).evoluciona_de is None)
    esperar_error("borrar uno que no existe", pokemon_repo.borrar, bulbasaur.id)


if __name__ == "__main__":
    main()
