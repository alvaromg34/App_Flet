"""Arranque del panel de administración de Pokémon con Flet 1.0."""

import flet as ft

from app.principal import AplicacionPrincipal


def main(page):
    """Configura la ventana y añade el componente principal de la aplicación."""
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
