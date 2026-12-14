"""Prueba por consola de los datos iniciales (fase 5, paso 5.3).

Comprueba que inicializar_datos() es idempotente: se puede ejecutar varias
veces sin duplicar nada. Usa su propia base de datos (prueba_seed.db), que
se borra al empezar.

Uso, desde la raíz del proyecto:
    python -m scripts.probar_seed
"""

import os

BD_PRUEBA = "prueba_seed.db"
if os.path.exists(BD_PRUEBA):
    os.remove(BD_PRUEBA)
os.environ["DATABASE_URL"] = f"sqlite:///{BD_PRUEBA}"
os.environ["ECHO_SQL"] = "false"  # aquí interesa ver los resultados, no el SQL

from app.repositories import catalogo_repo, pokemon_repo  # noqa: E402
from app.services.seed_service import inicializar_datos  # noqa: E402


def comprobar(descripcion, condicion):
    """Imprime OK o FALLO según se cumpla la condición.

    Parámetros:
        descripcion: qué se está comprobando.
        condicion: True si el resultado es el esperado.
    """
    print(("OK    " if condicion else "FALLO ") + descripcion)


def contar():
    """Devuelve cuántos registros hay de cada cosa en la base de datos."""
    return (
        len(catalogo_repo.listar("generacion")),
        len(catalogo_repo.listar("tipo")),
        len(catalogo_repo.listar("movimiento")),
        len(pokemon_repo.listar()),
    )


def main():
    """Ejecuta el seed varias veces y comprueba que no duplica."""
    primera = inicializar_datos()
    comprobar(f"la primera vez crea todo: {primera}",
              primera == {"generaciones": 9, "tipos": 18, "movimientos": 12, "pokemon": 7})
    antes = contar()

    segunda = inicializar_datos()
    comprobar(f"la segunda vez no crea nada: {segunda}", not any(segunda.values()))
    comprobar(f"y los totales siguen igual {contar()}", contar() == antes)

    for _ in range(3):
        inicializar_datos()
    comprobar("tras 3 veces más, nada duplicado", contar() == antes)

    charizard = next(p for p in pokemon_repo.listar() if p.nombre == "Charizard")
    comprobar("Charizard tiene sus tipos (Fuego y Volador)",
              sorted(t.nombre for t in charizard.tipos) == ["Fuego", "Volador"])
    comprobar("y evoluciona de Charmeleon al nivel 36",
              charizard.evoluciona_de.nombre == "Charmeleon" and charizard.nivel_evolucion == 36)

    fuego = next(t for t in catalogo_repo.listar("tipo") if t.nombre == "Fuego")
    catalogo_repo.actualizar("tipo", fuego.id, "fuego")
    inicializar_datos()
    comprobar("si renombro «Fuego» a «fuego», no crea otro «Fuego»", contar() == antes)

    squirtle = next(p for p in pokemon_repo.listar() if p.nombre == "Squirtle")
    pokemon_repo.borrar(squirtle.id)
    recuperado = inicializar_datos()
    comprobar(f"si borro a Squirtle, lo vuelve a crear (solo a él): {recuperado}",
              recuperado == {"generaciones": 0, "tipos": 0, "movimientos": 0, "pokemon": 1})


if __name__ == "__main__":
    main()
