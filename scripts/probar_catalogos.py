"""Prueba por consola del repositorio de catálogos (fase 5, paso 1).

Usa su propia base de datos (prueba_catalogos.db), que se borra al empezar,
y la llena con los datos iniciales del seed.

Uso, desde la raíz del proyecto:
    python -m scripts.probar_catalogos
"""

import os

BD_PRUEBA = "prueba_catalogos.db"
if os.path.exists(BD_PRUEBA):
    os.remove(BD_PRUEBA)
os.environ["DATABASE_URL"] = f"sqlite:///{BD_PRUEBA}"
os.environ["ECHO_SQL"] = "false"

from app.repositories import catalogo_repo  # noqa: E402
from app.repositories.errores import ErrorDatos  # noqa: E402
from app.services.seed_service import inicializar_datos  # noqa: E402


def comprobar(descripcion, condicion):
    """Imprime OK o FALLO según se cumpla la condición.

    Parámetros:
        descripcion: qué se está comprobando.
        condicion: True si el resultado es el esperado.
    """
    print(("OK    " if condicion else "FALLO ") + descripcion)


def esperar_error(descripcion, funcion, *argumentos):
    """Comprueba que una llamada lanza ErrorDatos y muestra su mensaje.

    Parámetros:
        descripcion: qué se está comprobando.
        funcion: función del repositorio que se llama.
        argumentos: argumentos de la función.
    """
    try:
        funcion(*argumentos)
        comprobar(descripcion + " (debía dar error)", False)
    except ErrorDatos as error:
        comprobar(f"{descripcion} → {error}", True)


def buscar(catalogo, nombre):
    """Devuelve el elemento del catálogo con ese nombre, o None.

    Parámetros:
        catalogo: nombre del catálogo.
        nombre: nombre exacto.
    """
    return next((e for e in catalogo_repo.listar(catalogo) if e.nombre == nombre), None)


def main():
    """Prueba crear, editar, contar usos y borrar en los catálogos."""
    inicializar_datos()
    comprobar("las generaciones salen en orden I, II, III...", [g.nombre for g in catalogo_repo.listar("generacion")][:3] == ["Generación I", "Generación II", "Generación III"])

    usos = {e.nombre: n for e, n in catalogo_repo.listar_con_usos("tipo")}
    comprobar(f"listar_con_usos en una consulta: Fuego={usos['Fuego']}, Volador={usos['Volador']}, Hielo={usos['Hielo']}", (usos["Fuego"], usos["Volador"], usos["Hielo"]) == (3, 1, 0))

    hielo = buscar("tipo", "Hielo")
    comprobar("Hielo no lo usa ningún Pokémon", catalogo_repo.contar_usos("tipo", hielo.id) == 0)
    fuego = buscar("tipo", "Fuego")
    comprobar(f"Fuego lo usan {catalogo_repo.contar_usos('tipo', fuego.id)} Pokémon (Charmander, Charmeleon, Charizard)", catalogo_repo.contar_usos("tipo", fuego.id) == 3)

    nuevo = catalogo_repo.crear("movimiento", "  Hiperrayo  ")
    comprobar(f"crear quita los espacios: «{nuevo.nombre}»", nuevo.nombre == "Hiperrayo")
    esperar_error("crear repetido", catalogo_repo.crear, "movimiento", "Hiperrayo")
    esperar_error("crear repetido en minúsculas y sin tilde", catalogo_repo.crear, "tipo", "psiquico")
    esperar_error("crear repetido con mayúsculas y espacios", catalogo_repo.crear, "tipo", "  PSÍQUICO ")
    otro = catalogo_repo.crear("generacion", "Acero")
    comprobar("el mismo nombre en OTRO catálogo sí se permite (Acero tipo y Acero generación)", otro.nombre == "Acero")
    catalogo_repo.borrar("generacion", otro.id)
    esperar_error("crear vacío", catalogo_repo.crear, "tipo", "   ")
    esperar_error("catálogo inexistente", catalogo_repo.crear, "familia", "Nature")

    editado = catalogo_repo.actualizar("movimiento", nuevo.id, "Hiper Rayo")
    comprobar("actualizar cambia el nombre", editado.nombre == "Hiper Rayo")
    comprobar("se puede corregir la mayúscula del propio nombre", catalogo_repo.actualizar("movimiento", nuevo.id, "hiper rayo").nombre == "hiper rayo")
    catalogo_repo.actualizar("movimiento", nuevo.id, "Hiper Rayo")
    esperar_error("renombrar a otro existente cambiando mayúsculas", catalogo_repo.actualizar, "movimiento", nuevo.id, "placaje")
    esperar_error("renombrar a uno que ya existe", catalogo_repo.actualizar, "movimiento", nuevo.id, "Placaje")

    esperar_error("borrar un tipo en uso", catalogo_repo.borrar, "tipo", fuego.id)
    esperar_error("borrar una generación en uso", catalogo_repo.borrar, "generacion", buscar("generacion", "Generación I").id)
    comprobar("borrar uno sin usar devuelve su nombre", catalogo_repo.borrar("tipo", hielo.id) == "Hielo")
    comprobar("y ya no aparece en la lista", buscar("tipo", "Hielo") is None)
    esperar_error("borrar uno que ya no existe", catalogo_repo.borrar, "tipo", hielo.id)


if __name__ == "__main__":
    main()
