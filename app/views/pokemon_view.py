"""Sección de Pokémon: listado en una tabla, alta, edición y borrado (fase 4).

La vista solo habla con los repositorios; no usa SQLAlchemy.
"""

import flet as ft

from app.components.dialogo_confirmar import confirmar
from app.components.estilo import RADIO, boton_principal, cabecera_seccion, chip_tipo, estilo_tabla, tarjeta
from app.modelos_3d import abrir_modelo_3d, obtener_modelo_3d
from app.repositories import pokemon_repo
from app.repositories.errores import ErrorDatos
from app.views.pokemon_form import FormularioPokemon


@ft.control
class PokemonView(ft.Column):
    """Muestra todos los Pokémon en un DataTable y permite crearlos, editarlos y borrarlos."""

    def init(self):
        """Prepara la cabecera con el botón «Nuevo», la tabla vacía y carga los datos."""
        super().init()  # imprescindible: el init() del control padre prepara su comportamiento (p. ej. que expand funcione)
        self.expand = True
        self.scroll = ft.ScrollMode.AUTO
        self.texto_total = ft.Text(color=ft.Colors.ON_SURFACE_VARIANT)
        self.tabla = ft.DataTable(
            column_spacing=28,
            columns=[
                ft.DataColumn(label=ft.Text("")),
                ft.DataColumn(label=ft.Text("Pokémon")),
                ft.DataColumn(label=ft.Text("Generación")),
                ft.DataColumn(label=ft.Text("Tipos")),
                ft.DataColumn(label=ft.Text("Ataque"), numeric=True),
                ft.DataColumn(label=ft.Text("Defensa"), numeric=True),
                ft.DataColumn(label=ft.Text("Shiny")),
                ft.DataColumn(label=ft.Text("Acciones")),
            ],
            rows=[],
        )
        estilo_tabla(self.tabla)
        boton_nuevo = boton_principal("Nuevo Pokémon", ft.Icons.ADD, self.nuevo)
        self.spacing = 20
        self.controls = [
            cabecera_seccion("Pokémon", "Las especies registradas en la Pokédex.", ft.Icons.CATCHING_POKEMON, boton_nuevo),
            tarjeta(ft.Column([self.texto_total, ft.Row([self.tabla], scroll=ft.ScrollMode.AUTO)], spacing=8)),
        ]
        self.recargar()

    def _fila(self, pokemon):
        """Convierte un Pokémon en una fila de la tabla.

        Parámetros:
            pokemon: objeto Pokemon con sus relaciones ya cargadas por el repositorio.

        Devuelve:
            Un ft.DataRow con una celda por columna.
        """
        sin_imagen = ft.Icon(ft.Icons.CATCHING_POKEMON, color=ft.Colors.OUTLINE_VARIANT)
        if pokemon.imagen_url:
            imagen = ft.Image(src=pokemon.imagen_url, width=44, height=44, error_content=sin_imagen)
        else:
            imagen = sin_imagen
        # Recuadro detrás del sprite, como la casilla de la Pokédex
        imagen = ft.Container(
            content=imagen,
            width=52,
            height=52,
            bgcolor="#EDE6D2",
            border=ft.Border.all(1.5, ft.Colors.BLACK_26),
            border_radius=RADIO,
            alignment=ft.Alignment.CENTER,
        )
        nombre = ft.Column(spacing=0, controls=[ft.Text(pokemon.nombre, weight=ft.FontWeight.BOLD)])
        if pokemon.evoluciona_de is not None:
            texto = f"Evoluciona de {pokemon.evoluciona_de.nombre}"
            if pokemon.nivel_evolucion is not None:
                texto += f" (nivel {pokemon.nivel_evolucion})"
            nombre.controls.append(ft.Text(texto, size=12, color=ft.Colors.ON_SURFACE_VARIANT))
        if pokemon.tipos:
            tipos = ft.Row([chip_tipo(t.nombre) for t in pokemon.tipos], spacing=6)
        else:
            tipos = ft.Text("Sin tipo", italic=True, color=ft.Colors.ON_SURFACE_VARIANT)
        shiny = ft.Icon(ft.Icons.AUTO_AWESOME, color=ft.Colors.AMBER, tooltip="Shiny") if pokemon.shiny else ft.Text("")
        # data guarda el Pokémon en el botón para saber cuál se ha pulsado
        editar = ft.IconButton(icon=ft.Icons.EDIT_OUTLINED, tooltip="Editar", data=pokemon, on_click=self.editar)
        borrar = ft.IconButton(
            icon=ft.Icons.DELETE_OUTLINED,
            icon_color=ft.Colors.ERROR,
            tooltip="Borrar",
            data=pokemon,
            on_click=self.pedir_borrado,
        )
        acciones = [editar, borrar]
        if obtener_modelo_3d(pokemon.nombre) is not None:
            acciones.insert(0, ft.IconButton(
                icon=ft.Icons.VIEW_IN_AR,
                tooltip="Ver 3D",
                data=pokemon.nombre,
                on_click=self.ver_modelo_3d,
            ))
        return ft.DataRow(cells=[
            ft.DataCell(imagen),
            ft.DataCell(nombre),
            ft.DataCell(ft.Text(pokemon.generacion.nombre)),
            ft.DataCell(tipos),
            ft.DataCell(ft.Text(str(pokemon.ataque))),
            ft.DataCell(ft.Text(str(pokemon.defensa))),
            ft.DataCell(shiny),
            ft.DataCell(ft.Row(acciones, spacing=0)),
        ])

    def recargar(self):
        """Vuelve a pedir los Pokémon al repositorio y rehace las filas.

        Se llama al arrancar y después de crear, editar o borrar, para que la
        tabla refleje siempre lo que hay en la base de datos.
        """
        pokemons = pokemon_repo.listar()
        self.tabla.rows = [self._fila(p) for p in pokemons]
        if pokemons:
            self.texto_total.value = f"{len(pokemons)} Pokémon registrados."
        else:
            self.texto_total.value = "Todavía no hay Pokémon. Pulsa «Inicializar datos» en Catálogos para cargar los de ejemplo."

    def avisar(self, mensaje):
        """Muestra un mensaje breve en la parte inferior de la ventana.

        Parámetros:
            mensaje: texto que se muestra.
        """
        self.page.show_dialog(ft.SnackBar(content=ft.Text(mensaje)))

    def tras_guardar(self, mensaje):
        """Recarga la tabla y avisa del resultado después de guardar en el formulario.

        Aquí update() es imprescindible: la actualización automática de Flet 1.0
        no actúa si durante el evento ya se ha llamado a algún update(), y
        page.pop_dialog() y page.show_dialog() lo llaman por dentro. Sin esta
        línea, la tabla no cambia hasta que se sale de la sección y se vuelve.

        Parámetros:
            mensaje: texto de éxito que devuelve el formulario.
        """
        self.recargar()
        self.update()
        self.avisar(mensaje)

    def nuevo(self, evento):
        """Abre el formulario vacío para crear un Pokémon.

        Parámetros:
            evento: evento del botón «Nuevo Pokémon» (no se usa).
        """
        FormularioPokemon(self.page, self.tras_guardar).abrir()

    def ver_modelo_3d(self, evento):
        if not abrir_modelo_3d(self.page, evento.control.data):
            self.avisar("No se encontraron las vistas del modelo.")

    def editar(self, evento):
        """Abre el formulario relleno con los datos del Pokémon de esa fila.

        Parámetros:
            evento: evento del botón de editar; evento.control.data es el Pokémon.
        """
        FormularioPokemon(self.page, self.tras_guardar, pokemon=evento.control.data).abrir()

    def pedir_borrado(self, evento):
        """Pide confirmación antes de borrar el Pokémon de esa fila.

        Parámetros:
            evento: evento del botón de borrar; evento.control.data es el Pokémon.
        """
        pokemon = evento.control.data
        confirmar(
            self.page,
            "Borrar Pokémon definitivamente",
            f"¿Seguro que quieres borrar a «{pokemon.nombre}»? Esta acción no se puede deshacer.",
            lambda: self.borrar(pokemon),
        )

    def borrar(self, pokemon):
        """Borra el Pokémon con el repositorio, refresca la tabla y avisa del resultado.

        Parámetros:
            pokemon: el Pokémon que se ha confirmado borrar.
        """
        try:
            nombre = pokemon_repo.borrar(pokemon.id)
            mensaje = f"El Pokémon {nombre} ha sido borrado."
        except ErrorDatos as error:
            mensaje = str(error)
        self.recargar()
        self.update()  # igual que al guardar: pop_dialog ya llamó a update() y no hay actualización automática
        self.avisar(mensaje)
