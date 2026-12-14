"""Arranque del panel de administración de Pokémon con Flet 1.0."""

import flet as ft

from app.components.estilo import aplicar_tema
from app.database import crear_tablas
from app.principal import AplicacionPrincipal


def main(page):
    """Configura la ventana y añade el componente principal de la aplicación.

    Parámetros:
        page: la página (ventana) que crea Flet al arrancar.
    """
    crear_tablas()  # si la base de datos es nueva, crea las tablas antes de que las vistas consulten
    page.title = "Panel de administración de Pokémon de Bruno y Álvaro"
    page.padding = 0
    aplicar_tema(page)  # colores, fuente pixelada y formas cuadradas (app/components/estilo.py)
    page.window.width = 1280
    page.window.height = 820
    page.window.min_width = 900
    page.window.min_height = 600
    aplicacion = AplicacionPrincipal()
    page.add(aplicacion)
    page.overlay.append(aplicacion.companero)  # el Pokémon compañero pasea por encima de la app


if __name__ == "__main__":
    ft.run(main)
