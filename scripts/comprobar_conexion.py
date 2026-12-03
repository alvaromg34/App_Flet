"""Comprueba la conexión con la base de datos (fase 2, paso 2).

Uso, desde la raíz del proyecto y con el entorno virtual activado:
    python -m scripts.comprobar_conexion
"""

from sqlalchemy import text

from app import config
from app.database import SessionLocal, engine


def main():
    """Muestra a qué base de datos se conecta y comprueba que las claves foráneas están activas."""
    print("Base de datos:", config.DATABASE_URL)
    print("Motor:", engine.dialect.name)

    with SessionLocal() as session:
        if engine.dialect.name == "sqlite":
            version = session.execute(text("SELECT sqlite_version()")).scalar()
            fk = session.execute(text("PRAGMA foreign_keys")).scalar()
            print("Versión de SQLite:", version)
            print("Claves foráneas activas:", "sí" if fk == 1 else "NO")
        else:
            print("Conexión correcta:", session.execute(text("SELECT 1")).scalar() == 1)


if __name__ == "__main__":
    main()
