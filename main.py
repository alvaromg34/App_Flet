"""Punto de entrada del Panel de administración de Digimon.

Fase 0: solo comprueba que Flet 1.0 está bien instalado mostrando un
"Hola mundo" en una ventana de escritorio.
"""

import flet as ft


def main(page):
    """Configura la página principal y muestra el mensaje de bienvenida.

    Parámetros:
        page: la página (ventana) que Flet crea al arrancar la app.
    """
    page.title = "Panel de administración de Digimon de Bruno y Álvaro"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    page.add(
        ft.Text("Hola mundo", size=32, weight=ft.FontWeight.BOLD, color=ft.Colors.RED),
        ft.Text("Panel de administración de Digimon · Fase 0", color=ft.Colors.BLUE_GREY),
    )


# Flet 1.0: se arranca con ft.run (ft.app ya no existe)
ft.run(main)
