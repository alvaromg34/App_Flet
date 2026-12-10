"""Carga los datos iniciales en la base de datos del .env (pokemon.db).

Se puede ejecutar varias veces: no duplica nada.

Uso, desde la raíz del proyecto:
    python -m scripts.seed
"""

from app.services.seed_service import inicializar_datos


def main():
    """Ejecuta la carga e informa de lo que se ha creado."""
    creados = inicializar_datos()
    if any(creados.values()):
        print("Datos cargados:", creados)
    else:
        print("No se ha creado nada: los datos ya estaban cargados.")


if __name__ == "__main__":
    main()
