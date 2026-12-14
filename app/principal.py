"""Componente principal del panel y coordinación de la navegación."""

import flet as ft

from app.components.barra_navegacion import BarraNavegacion
from app.views.catalogos_view import CatalogosView
from app.views.pokemon_view import PokemonView
from app.views.usuarios_view import UsuariosView


@ft.control
class AplicacionPrincipal(ft.Column):
    """Combina una cabecera, una barra lateral y una única sección visible."""

    def init(self):
        """Crea las vistas una vez y muestra inicialmente la sección Pokémon."""
        super().init()  # imprescindible: el init() del control padre prepara su comportamiento (p. ej. que expand funcione)
        self.expand = True
        self.spacing = 0
        self.horizontal_alignment = ft.CrossAxisAlignment.STRETCH

        # El orden coincide con los destinos de la barra lateral.
        self.vistas = [PokemonView(), CatalogosView(), UsuariosView()]
        self.barra = BarraNavegacion(on_change=self.cambiar_seccion)
        self.area_contenido = ft.Container(
            content=self.vistas[0],
            expand=True,
            padding=24,
        )
        self.controls = [
            ft.Container(
                padding=20,
                content=ft.Row(
                    controls=[
                        ft.Icon(ft.Icons.CATCHING_POKEMON, color=ft.Colors.RED, size=32),
                        ft.Column(
                            expand=True,
                            spacing=2,
                            controls=[
                                ft.Text("Panel Pokémon", size=24, weight=ft.FontWeight.BOLD),
                                ft.Text("Bruno y Álvaro · Administración de Pokémons"),
                            ],
                        ),
                    ],
                ),
            ),
            ft.Divider(height=1),
            ft.Row(
                expand=True,
                spacing=0,
                vertical_alignment=ft.CrossAxisAlignment.STRETCH,
                controls=[self.barra, ft.VerticalDivider(width=1), self.area_contenido],
            ),
        ]

    def cambiar_seccion(self, evento):
        """Sustituye el contenido con el índice recibido en NavigationRail.on_change.

        Parámetros:
            evento: evento de la barra; control.selected_index identifica la sección.

        Se reemplaza content, sin añadir otra vista a la página. update() envía
        el cambio al cliente de Flet para que lo muestre inmediatamente.
        """
        indice = evento.control.selected_index
        if indice is None:
            return
        vista = self.vistas[indice]
        # Al entrar en una sección se recargan sus datos: lo que se cambió en
        # otra sección (p. ej. renombrar un tipo) se ve al momento.
        if hasattr(vista, "recargar"):
            vista.recargar()
        self.area_contenido.content = vista
        self.area_contenido.update()
