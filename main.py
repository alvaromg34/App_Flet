"""Arranque del panel de administración de Pokémon con Flet 1.0."""

import flet as ft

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
    page.theme = ft.Theme(color_scheme_seed=ft.Colors.RED)
    page.window.width = 1000
    page.window.height = 700
    page.window.min_width = 640
    page.window.min_height = 480
    page.add(AplicacionPrincipal())


if __name__ == "__main__":
    ft.run(main)
