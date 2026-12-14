"""Sección de usuarios preparada para incorporar la gestión y los roles."""

import flet as ft

from app.components.estilo import cabecera_seccion, tarjeta


@ft.control
class UsuariosView(ft.Column):
    """Vista provisional de los usuarios de la aplicación."""

    def init(self):
        """Muestra el espacio reservado para la gestión de usuarios."""
        super().init()  # imprescindible: el init() del control padre prepara su comportamiento (p. ej. que expand funcione)
        self.expand = True
        self.spacing = 20
        aviso = ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=8,
            controls=[
                ft.Icon(ft.Icons.ADMIN_PANEL_SETTINGS, size=64, color=ft.Colors.OUTLINE_VARIANT),
                ft.Text("Pokeparada Siguiente...", size=20, weight=ft.FontWeight.BOLD),
                ft.Text("Aquí se gestionarán los usuarios y sus permisos (inicio de sesión y roles).",
                        color=ft.Colors.ON_SURFACE_VARIANT),
            ],
        )
        self.controls = [
            cabecera_seccion("Usuarios", "Cuentas de acceso al panel.", ft.Icons.PEOPLE),
            tarjeta(ft.Container(content=aviso, alignment=ft.Alignment.CENTER, padding=40)),
        ]
