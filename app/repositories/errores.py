"""Errores de la capa de datos."""


class ErrorDatos(Exception):
    """Error de la base de datos con un mensaje pensado para enseñárselo al usuario.

    Los repositorios lo lanzan en lugar de los errores internos de SQLAlchemy
    (por ejemplo IntegrityError), así la vista solo tiene que mostrar el texto.
    """
