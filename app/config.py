"""Configuración de la aplicación (app/config.py).

Lee los valores del archivo .env (que no se sube a Git) para que el código
no contenga datos de conexión. Cambiar de SQLite a MariaDB solo requiere
cambiar DATABASE_URL en el .env.
"""

import os
from pathlib import Path

from dotenv import load_dotenv

# Raíz del proyecto: la carpeta que contiene a app/
RAIZ_PROYECTO = Path(__file__).resolve().parent.parent

# Carga las variables del .env de la raíz (si ya existen en el entorno, no las pisa).
# Con la ruta explícita funciona aunque se ejecute desde otra carpeta.
load_dotenv(RAIZ_PROYECTO / ".env")



def _sqlite_desde_la_raiz(url):
    """Convierte una ruta relativa de SQLite en absoluta, partiendo de la raíz del proyecto.

    «flet run» arranca la app con la carpeta de trabajo en .flet/storage/data,
    así que una ruta relativa como sqlite:///pokemon.db crearía allí otra base
    de datos vacía. Las URL de otros motores (MariaDB) y las rutas absolutas
    no se tocan.

    Parámetros:
        url: cadena de conexión leída del .env.

    Devuelve:
        La misma URL, con la ruta del archivo absoluta si era SQLite relativa.
    """
    prefijo = "sqlite:///"
    if not url.startswith(prefijo):
        return url
    ruta = url[len(prefijo):]
    if ruta == ":memory:" or Path(ruta).is_absolute():
        return url
    return prefijo + str(RAIZ_PROYECTO / ruta)


# Cadena de conexión a la base de datos
DATABASE_URL = _sqlite_desde_la_raiz(os.getenv("DATABASE_URL", "sqlite:///pokemon.db"))

# Si es True, SQLAlchemy muestra en consola cada sentencia SQL que ejecuta
ECHO_SQL = os.getenv("ECHO_SQL", "false").lower() == "true"
