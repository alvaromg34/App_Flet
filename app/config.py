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

# Cadena de conexión a la base de datos
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///pokemon.db")

# Si es True, SQLAlchemy muestra en consola cada sentencia SQL que ejecuta
ECHO_SQL = os.getenv("ECHO_SQL", "false").lower() == "true"
