"""Diálogo de confirmación reutilizable (borrar Pokémon, catálogos, usuarios...)."""

import flet as ft


def confirmar(page, titulo, mensaje, al_confirmar, texto_boton="Borrar"):
    """Muestra un diálogo con Cancelar / Confirmar y ejecuta una acción solo si se confirma.

    Parámetros:
        page: la página de Flet donde se muestra el diálogo.
        titulo: título del diálogo.
        mensaje: pregunta que se le hace al usuario.
        al_confirmar: función sin parámetros que se ejecuta al pulsar el botón de confirmar.
        texto_boton: texto del botón de confirmar (por defecto «Borrar»).
    """

    def cancelar(evento):
        """Cierra el diálogo sin hacer nada.

        Parámetros:
            evento: evento del botón Cancelar (no se usa).
        """
        page.pop_dialog()

    def aceptar(evento):
        """Cierra el diálogo y ejecuta la acción confirmada.

        Parámetros:
            evento: evento del botón de confirmar (no se usa).
        """
        page.pop_dialog()
        al_confirmar()

    dialogo = ft.AlertDialog(
        modal=True,  # obliga a elegir: no se cierra pulsando fuera
        title=ft.Text(titulo),
        content=ft.Text(mensaje),
        actions=[
            ft.TextButton(content="Cancelar", on_click=cancelar),
            ft.Button(
                content=texto_boton,
                icon=ft.Icons.DELETE_OUTLINED,
                color=ft.Colors.ON_ERROR,
                bgcolor=ft.Colors.ERROR,
                on_click=aceptar,
            ),
        ],
    )
    page.show_dialog(dialogo)
