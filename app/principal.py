"""Componente principal del panel y coordinación de la navegación."""

import flet as ft

from app.components.barra_navegacion import BarraNavegacion
from app.components.companero import Companero, sprite_de
from app.components.estilo import AZUL_LENTE, CREMA, GRIS_CARBON, RADIO, ROJO_OSCURO, texto_pixel
from app.repositories import pokemon_repo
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
        # El compañero lo añade main.py a page.overlay; aquí está el desplegable para elegirlo
        self.companero = Companero()
        # Miniatura del compañero actual y desplegable para cambiarlo (en la cabecera)
        self.mini_companero = ft.Image(
            src=self.companero.imagen.src,
            width=40,
            height=40,
            fit=ft.BoxFit.CONTAIN,
            error_content=ft.Icon(ft.Icons.CATCHING_POKEMON, color=ROJO_OSCURO),
        )
        self.selector_companero = ft.Dropdown(
            width=175,
            dense=True,
            border=ft.NoInputBorder(),  # sin borde: ya lo pone el panel que lo rodea
            content_padding=ft.Padding.only(left=4, right=0),
            text_style=ft.TextStyle(weight=ft.FontWeight.BOLD, color=GRIS_CARBON, size=14),
            menu_style=ft.MenuStyle(
                bgcolor=CREMA,
                side=ft.BorderSide(3, GRIS_CARBON),
                shape=ft.RoundedRectangleBorder(radius=RADIO),
            ),
            on_select=self.elegir_companero,  # Flet 1.0: on_select, no on_change
        )
        self._cargar_companeros()
        # La «pantalla» de la Pokédex: panel crema con marco oscuro donde se ven las secciones
        self.area_contenido = ft.Container(
            content=self.vistas[0],
            expand=True,
            padding=24,
            bgcolor=CREMA,
            border=ft.Border.all(4, GRIS_CARBON),
            border_radius=RADIO,
            margin=ft.Padding.only(left=4, top=16, right=20, bottom=20),
        )
        self.controls = [
            self._cabecera(),
            ft.Row(
                expand=True,
                spacing=0,
                vertical_alignment=ft.CrossAxisAlignment.STRETCH,
                controls=[self.barra, self.area_contenido],
            ),
        ]

    def _led(self, color, tamano=14):
        """Luz redonda de la Pokédex.

        Parámetros:
            color: color de la luz.
            tamano: diámetro en píxeles.
        """
        return ft.Container(
            width=tamano,
            height=tamano,
            bgcolor=color,
            border=ft.Border.all(2, GRIS_CARBON),
            border_radius=tamano,
        )

    def _panel_companero(self):
        """Recuadro de la cabecera con la miniatura del compañero y el desplegable.

        Devuelve:
            Un Container con aspecto de pantallita de la Pokédex.
        """
        ventana = ft.Container(
            content=self.mini_companero,
            width=48,
            height=48,
            bgcolor=ft.Colors.WHITE,
            border=ft.Border.all(2, GRIS_CARBON),
            border_radius=2,
            alignment=ft.Alignment.CENTER,
        )
        return ft.Container(
            bgcolor=CREMA,
            border=ft.Border.all(3, GRIS_CARBON),
            border_radius=RADIO,
            shadow=ft.BoxShadow(blur_radius=0, color=GRIS_CARBON, offset=ft.Offset(4, 4)),
            padding=ft.Padding.only(left=8, top=6, right=4, bottom=6),
            tooltip="Elige el Pokémon que te acompaña",
            content=ft.Row(
                spacing=8,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ventana,
                    ft.Column(
                        spacing=0,
                        controls=[
                            ft.Container(
                                content=texto_pixel("COMPAÑERO", size=8, color=ROJO_OSCURO),
                                padding=ft.Padding.only(left=4, top=2),
                            ),
                            self.selector_companero,
                        ],
                    ),
                ],
            ),
        )

    def _cabecera(self):
        """Parte de arriba de la Pokédex: lente azul, tres luces y el título.

        Devuelve:
            Un Container con la cabecera.
        """
        lente = ft.Container(
            width=58,
            height=58,
            border_radius=58,
            bgcolor=ft.Colors.WHITE,
            border=ft.Border.all(3, GRIS_CARBON),
            alignment=ft.Alignment.CENTER,
            content=ft.Container(
                width=42,
                height=42,
                border_radius=42,
                bgcolor=AZUL_LENTE,
                border=ft.Border.all(2, GRIS_CARBON),
            ),
        )
        luces = ft.Row(
            [self._led("#FF3B3B"), self._led("#FFD733"), self._led("#3DCB5C")],
            spacing=8,
            vertical_alignment=ft.CrossAxisAlignment.START,
        )
        titulo = ft.Column(
            expand=True,
            spacing=8,
            controls=[
                texto_pixel("PANEL POKÉDEX", size=20, color=ft.Colors.WHITE),
                ft.Text("Bruno y Álvaro · Administración de Pokémon", color=ft.Colors.WHITE_70),
            ],
        )
        return ft.Container(
            bgcolor=ROJO_OSCURO,
            padding=ft.Padding.symmetric(horizontal=24, vertical=14),
            border=ft.Border.only(bottom=ft.BorderSide(4, GRIS_CARBON)),
            content=ft.Row(
                spacing=18,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[lente, ft.Column([luces], height=58), titulo, self._panel_companero()],
            ),
        )

    def _cargar_companeros(self):
        """Rellena el desplegable con los Pokémon que tienen imagen.

        Se vuelve a llamar al cambiar de sección, para que los Pokémon nuevos
        aparezcan. Si no hay ninguno elegido, se elige a Pikachu (o al primero).
        """
        self.pokemons_con_imagen = {str(p.id): p for p in pokemon_repo.listar() if p.imagen_url}
        self.selector_companero.options = [
            ft.DropdownOption(
                key=clave,
                text=p.nombre,
                # en la lista cada Pokémon sale con su miniatura
                content=ft.Row(
                    spacing=10,
                    controls=[
                        ft.Image(src=p.imagen_url, width=32, height=32, fit=ft.BoxFit.CONTAIN),
                        ft.Text(p.nombre, weight=ft.FontWeight.BOLD, color=GRIS_CARBON),
                    ],
                ),
            )
            for clave, p in self.pokemons_con_imagen.items()
        ]
        if self.selector_companero.value not in self.pokemons_con_imagen:
            por_defecto = next((c for c, p in self.pokemons_con_imagen.items() if p.nombre == "Pikachu"), None)
            if por_defecto is None and self.pokemons_con_imagen:
                por_defecto = next(iter(self.pokemons_con_imagen))
            self.selector_companero.value = por_defecto
            if por_defecto is not None:
                elegido = self.pokemons_con_imagen[por_defecto]
                self.companero.nombre = elegido.nombre
                self.companero.imagen.src = sprite_de(elegido.imagen_url)
                self.mini_companero.src = self.companero.imagen.src

    def elegir_companero(self, evento):
        """Cambia el compañero por el Pokémon elegido en el desplegable.

        Parámetros:
            evento: evento on_select del Dropdown; su valor es el id del Pokémon.
        """
        elegido = self.pokemons_con_imagen.get(self.selector_companero.value)
        if elegido is not None:
            self.companero.cambiar(elegido.nombre, elegido.imagen_url)
            self.mini_companero.src = self.companero.imagen.src
            self.mini_companero.update()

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
        self._cargar_companeros()
        self.area_contenido.content = vista
        self.update()  # también refresca el desplegable del compañero
