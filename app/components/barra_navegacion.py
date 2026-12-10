"""Barra lateral compartida por las secciones del panel."""

import flet as ft


@ft.control
class BarraNavegacion(ft.NavigationRail):
    """Ofrece los destinos Pokémon, Catálogos y Usuarios en ese orden."""

    def init(self):
        """Configura los destinos y conserva el manejador on_change recibido."""
        super().init()  # imprescindible: el init() del control padre prepara su comportamiento (p. ej. que expand funcione)
        self.selected_index = 0
        self.label_type = ft.NavigationRailLabelType.ALL
        self.min_width = 112
        self.width = 112
        self.group_alignment = -1
        self.scrollable = True
        self.destinations = [
            ft.NavigationRailDestination(icon=ft.Icons.CATCHING_POKEMON, label="Pokémon"),
            ft.NavigationRailDestination(icon=ft.Icons.CATEGORY_OUTLINED, label="Catálogos"),
            ft.NavigationRailDestination(icon=ft.Icons.PEOPLE_OUTLINED, label="Usuarios"),
        ]
