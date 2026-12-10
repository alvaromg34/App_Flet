"""Sección de usuarios preparada para incorporar la gestión y los roles."""

import flet as ft


@ft.control
class UsuariosView(ft.Column):
    """Vista provisional de los usuarios de la aplicación."""

    def init(self):
        """Muestra el espacio reservado para la gestión de usuarios."""
        super().init()  # imprescindible: el init() del control padre prepara su comportamiento (p. ej. que expand funcione)
        self.expand = True
        self.scroll = ft.ScrollMode.AUTO
        self.controls = [
            ft.Text("Usuarios", size=28, weight=ft.FontWeight.BOLD),
            ft.Text("Aquí podrás gestionar los usuarios y sus permisos."),
        ]
