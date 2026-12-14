"""Barra lateral compartida por las secciones del panel."""

import flet as ft

from app.components.estilo import CREMA, FUENTE_PIXEL, GRIS_CARBON, RADIO


@ft.control
class BarraNavegacion(ft.NavigationRail):
    """Ofrece los destinos Pokémon, Catálogos y Usuarios en ese orden."""

    def init(self):
        """Configura el aspecto y los tres destinos de la barra.

        El manejador on_change no se toca aquí: se recibe al crear la barra
        (BarraNavegacion(on_change=...)) y lo define AplicacionPrincipal.
        """
        super().init()  # imprescindible: el init() del control padre prepara su comportamiento (p. ej. que expand funcione)
        self.selected_index = 0
        self.label_type = ft.NavigationRailLabelType.ALL
        self.min_width = 120
        self.width = 120
        self.group_alignment = -0.9
        self.scrollable = True
        self.bgcolor = ft.Colors.TRANSPARENT  # se ve el cuerpo rojo de la Pokédex
        # Indicador cuadrado color crema, como una tecla iluminada
        self.indicator_color = CREMA
        self.indicator_shape = ft.RoundedRectangleBorder(radius=RADIO, side=ft.BorderSide(2, GRIS_CARBON))
        self.selected_label_text_style = ft.TextStyle(font_family=FUENTE_PIXEL, size=9, color=ft.Colors.WHITE)
        self.unselected_label_text_style = ft.TextStyle(font_family=FUENTE_PIXEL, size=9, color=ft.Colors.WHITE_70)
        # Icono blanco normalmente y oscuro sobre la tecla crema cuando está seleccionado
        self.destinations = [
            ft.NavigationRailDestination(
                icon=ft.Icon(ft.Icons.CATCHING_POKEMON_OUTLINED, color=ft.Colors.WHITE),
                selected_icon=ft.Icon(ft.Icons.CATCHING_POKEMON, color=GRIS_CARBON),
                label="POKÉMON",
            ),
            ft.NavigationRailDestination(
                icon=ft.Icon(ft.Icons.CATEGORY_OUTLINED, color=ft.Colors.WHITE),
                selected_icon=ft.Icon(ft.Icons.CATEGORY, color=GRIS_CARBON),
                label="CATÁLOGOS",
            ),
            ft.NavigationRailDestination(
                icon=ft.Icon(ft.Icons.PEOPLE_OUTLINED, color=ft.Colors.WHITE),
                selected_icon=ft.Icon(ft.Icons.PEOPLE, color=GRIS_CARBON),
                label="USUARIOS",
            ),
        ]
