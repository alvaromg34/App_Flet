"""Modelos de la base de datos (alternativa A: una tabla por catálogo).

Cada clase es una tabla y cada objeto, una fila. Las anotaciones Mapped[...]
son obligatorias en SQLAlchemy 2.0: definen el tipo de cada columna y si
admite NULL (Mapped[str] = NOT NULL, Mapped[str | None] = admite NULL).

Diagrama y reglas en docs/modelo_datos.md.
"""

from sqlalchemy import Column, ForeignKey, String, Table
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


# ---------------------------------------------------------------------------
# Tablas intermedias (relaciones N:M)
# No son clases porque solo guardan parejas de ids. En una Table() de
# asociación se usa Column(): es la forma oficial también en SQLAlchemy 2.0.
# ---------------------------------------------------------------------------

pokemon_tipo = Table(
    "pokemon_tipo",
    Base.metadata,
    # Si se borra el Pokémon, se borran sus filas aquí (CASCADE)
    Column("pokemon_id", ForeignKey("pokemon.id", ondelete="CASCADE"), primary_key=True),
    # Si el tipo está en uso, la base de datos no deja borrarlo (RESTRICT)
    Column("tipo_id", ForeignKey("tipo.id", ondelete="RESTRICT"), primary_key=True),
)

pokemon_movimiento = Table(
    "pokemon_movimiento",
    Base.metadata,
    Column("pokemon_id", ForeignKey("pokemon.id", ondelete="CASCADE"), primary_key=True),
    Column("movimiento_id", ForeignKey("movimiento.id", ondelete="RESTRICT"), primary_key=True),
)


# ---------------------------------------------------------------------------
# Usuarios
# ---------------------------------------------------------------------------

class Usuario(Base):
    """Usuario de la aplicación (administrador o usuario de consulta)."""

    __tablename__ = "usuario"

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(50), unique=True)
    nombre: Mapped[str] = mapped_column(String(100))
    password_hash: Mapped[str] = mapped_column(String(255))
    rol: Mapped[str] = mapped_column(String(20), default="usuario")  # "admin" o "usuario"
    activo: Mapped[bool] = mapped_column(default=True)

    def __repr__(self):
        """Devuelve un texto corto para identificar el objeto al imprimirlo (útil al depurar)."""
        return f"<Usuario {self.username} ({self.rol})>"


# ---------------------------------------------------------------------------
# Catálogos
# Al borrar un catálogo en uso tiene que decidir la base de datos (ON DELETE
# RESTRICT), no el ORM:
# - Generación (1:N): passive_deletes="all" → el ORM no pone generacion_id a
#   NULL en sus Pokémon aunque los tenga cargados.
# - Tipo y Movimiento (N:M): viewonly=True → la lista "pokemons" es de solo
#   lectura y el ORM nunca borra filas de la tabla intermedia desde este lado.
#   Con passive_deletes, si la lista estaba cargada, el ORM borraba antes esas
#   filas y el catálogo se eliminaba (comprobado el 2026-12-03).
# Los tipos y movimientos de un Pokémon se asignan desde Pokemon.tipos y
# Pokemon.movimientos, que sí se pueden modificar.
# ---------------------------------------------------------------------------

class Generacion(Base):
    """Generación en la que apareció el Pokémon (Generación I...). Relación 1:N con pokemon."""

    __tablename__ = "generacion"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(50), unique=True)

    pokemons: Mapped[list["Pokemon"]] = relationship(back_populates="generacion", passive_deletes="all")

    def __repr__(self):
        """Devuelve un texto corto para identificar el objeto al imprimirlo (útil al depurar)."""
        return f"<Generacion {self.nombre}>"


class Tipo(Base):
    """Tipo (Fuego, Agua...). Relación N:M con pokemon: un Pokémon tiene 1 o 2 tipos."""

    __tablename__ = "tipo"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(50), unique=True)

    # Solo lectura: ver el comentario de la sección de catálogos
    pokemons: Mapped[list["Pokemon"]] = relationship(secondary=pokemon_tipo, viewonly=True)

    def __repr__(self):
        """Devuelve un texto corto para identificar el objeto al imprimirlo (útil al depurar)."""
        return f"<Tipo {self.nombre}>"


class Movimiento(Base):
    """Movimiento (Ascuas, Impactrueno...). Relación N:M con pokemon: un Pokémon tiene al menos 1."""

    __tablename__ = "movimiento"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(50), unique=True)

    # Solo lectura: ver el comentario de la sección de catálogos
    pokemons: Mapped[list["Pokemon"]] = relationship(secondary=pokemon_movimiento, viewonly=True)

    def __repr__(self):
        """Devuelve un texto corto para identificar el objeto al imprimirlo (útil al depurar)."""
        return f"<Movimiento {self.nombre}>"


# ---------------------------------------------------------------------------
# Pokémon (especie)
# ---------------------------------------------------------------------------

class Pokemon(Base):
    """Especie de Pokémon. Ataque, defensa y shiny son sus valores base.

    La evolución es una autorrelación (la tabla apunta a sí misma):
    evoluciona_de_id indica de qué especie evoluciona y nivel_evolucion
    a qué nivel (vacío si evoluciona por otro método, p. ej. una piedra).
    """

    __tablename__ = "pokemon"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100), unique=True)
    imagen_url: Mapped[str | None] = mapped_column(String(255))  # puede faltar (casos límite de la API)
    ataque: Mapped[int]
    defensa: Mapped[int]
    shiny: Mapped[bool] = mapped_column(default=False)

    # Relación 1:N con generación: obligatoria por ser Mapped[int] sin None
    generacion_id: Mapped[int] = mapped_column(ForeignKey("generacion.id", ondelete="RESTRICT"))

    # Autorrelación de evolución: opcional. Si se borra la preevolución, queda a NULL
    evoluciona_de_id: Mapped[int | None] = mapped_column(ForeignKey("pokemon.id", ondelete="SET NULL"))
    nivel_evolucion: Mapped[int | None]

    # Relaciones para navegar entre objetos (no son columnas)
    generacion: Mapped["Generacion"] = relationship(back_populates="pokemons")
    tipos: Mapped[list["Tipo"]] = relationship(secondary=pokemon_tipo)  # 1 o 2 (lo valida la app)
    movimientos: Mapped[list["Movimiento"]] = relationship(
        secondary=pokemon_movimiento
    )  # al menos 1 (lo valida la app)
    # remote_side indica que, en esta relación, "el otro lado" es el id de la preevolución
    evoluciona_de: Mapped["Pokemon | None"] = relationship(back_populates="evoluciones", remote_side=[id])
    evoluciones: Mapped[list["Pokemon"]] = relationship(back_populates="evoluciona_de")

    def __repr__(self):
        """Devuelve un texto corto para identificar el objeto al imprimirlo (útil al depurar)."""
        return f"<Pokemon {self.nombre}>"
