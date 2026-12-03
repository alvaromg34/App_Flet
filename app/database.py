"""Conexión con la base de datos.

Define el engine (la conexión), la fábrica de sesiones y la clase Base de la
que heredan todos los modelos. Es el único sitio que sabe qué base de datos
se usa: el resto de la aplicación solo pide sesiones.
"""

from sqlalchemy import create_engine, event
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app import config

# ENGINE: se crea una sola vez para toda la aplicación
engine = create_engine(config.DATABASE_URL, echo=config.ECHO_SQL)


# SQLite no comprueba las claves foráneas si no se le pide en cada conexión.
# Sin esto, ON DELETE RESTRICT no haría nada y se podría borrar un nivel en uso.
if engine.dialect.name == "sqlite":

    @event.listens_for(engine, "connect")
    def activar_claves_foraneas(conexion_dbapi, registro_conexion):
        """Ejecuta PRAGMA foreign_keys=ON cada vez que se abre una conexión a SQLite.

        Parámetros:
            conexion_dbapi: la conexión de bajo nivel (sqlite3) recién abierta.
            registro_conexion: datos internos del pool de conexiones (no se usan).
        """
        cursor = conexion_dbapi.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()


# Fábrica de sesiones: cada "with SessionLocal() as session:" abre una transacción
SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    """Clase madre de todos los modelos (estilo SQLAlchemy 2.0)."""
    pass


def crear_tablas():
    """Crea en la base de datos las tablas de todos los modelos que no existan todavía.

    Importa app.models para que SQLAlchemy conozca las clases antes de crear
    las tablas. Si una tabla ya existe, no la modifica.
    """
    import app.models  # noqa: F401  (registra los modelos en Base.metadata)

    Base.metadata.create_all(engine)
