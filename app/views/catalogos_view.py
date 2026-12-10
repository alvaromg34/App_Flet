"""Sección de catálogos preparada para la fase 5."""

import flet as ft


@ft.control
class CatalogosView(ft.Column):
    """Vista provisional de generaciones, tipos y movimientos."""

    def init(self):
        """Muestra los catálogos que se podrán gestionar en esta sección."""
        super().init()  # imprescindible: el init() del control padre prepara su comportamiento (p. ej. que expand funcione)
        self.expand = True
        self.scroll = ft.ScrollMode.AUTO
        self.controls = [
            ft.Text("Catálogos", size=28, weight=ft.FontWeight.BOLD),
            ft.Text("Aquí podrás gestionar generaciones, tipos y movimientos."),
        ]
