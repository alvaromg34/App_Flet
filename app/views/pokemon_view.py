"""Sección de Pokémon preparada para incorporar el CRUD en la fase 4."""

import flet as ft


@ft.control
class PokemonView(ft.Column):
    """Vista provisional del catálogo de especies."""

    def init(self):
        """Muestra el título y el espacio reservado para el listado."""
        self.expand = True
        self.scroll = ft.ScrollMode.AUTO
        self.controls = [
            ft.Text("", size=28, weight=ft.FontWeight.BOLD),
            ft.Text("Catálogo de especies Pokémon · Listado disponible en la fase 4."),
        ]
