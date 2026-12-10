"""Sección de Pokémon: listado en una tabla (fase 4, paso 2).

La vista solo habla con el repositorio (pokemon_repo); no usa SQLAlchemy.
"""

import flet as ft

from app.repositories import pokemon_repo


@ft.control
class PokemonView(ft.Column):
    """Muestra todos los Pokémon en un DataTable y permite recargarlo."""

    def init(self):
        """Prepara el título, el contador, la tabla vacía y carga los datos."""
        super().init()  # imprescindible: el init() del control padre prepara su comportamiento (p. ej. que expand funcione)
        self.expand = True
        self.scroll = ft.ScrollMode.AUTO
        self.texto_total = ft.Text()
        self.tabla = ft.DataTable(
            columns=[
                ft.DataColumn(label=ft.Text("Imagen")),
                ft.DataColumn(label=ft.Text("Nombre")),
                ft.DataColumn(label=ft.Text("Generación")),
                ft.DataColumn(label=ft.Text("Tipos")),
                ft.DataColumn(label=ft.Text("Ataque"), numeric=True),
                ft.DataColumn(label=ft.Text("Defensa"), numeric=True),
                ft.DataColumn(label=ft.Text("Shiny")),
            ],
            rows=[],
        )
        self.controls = [
            ft.Text("Pokémon", size=28, weight=ft.FontWeight.BOLD),
            self.texto_total,
            self.tabla,
        ]
        self.recargar()

    def _fila(self, pokemon):
        """Convierte un Pokémon en una fila de la tabla.

        Parámetros:
            pokemon: objeto Pokemon con sus relaciones ya cargadas por el repositorio.

        Devuelve:
            Un ft.DataRow con una celda por columna.
        """
        if pokemon.imagen_url:
            imagen = ft.Image(
                src=pokemon.imagen_url,
                width=40,
                height=40,
                error_content=ft.Icon(ft.Icons.IMAGE_NOT_SUPPORTED_OUTLINED),
            )
        else:
            imagen = ft.Icon(ft.Icons.IMAGE_NOT_SUPPORTED_OUTLINED)
        tipos = " / ".join(t.nombre for t in pokemon.tipos) or "—"
        shiny = ft.Icon(ft.Icons.STAR, color=ft.Colors.AMBER) if pokemon.shiny else ft.Text("")
        return ft.DataRow(cells=[
            ft.DataCell(imagen),
            ft.DataCell(ft.Text(pokemon.nombre)),
            ft.DataCell(ft.Text(pokemon.generacion.nombre)),
            ft.DataCell(ft.Text(tipos)),
            ft.DataCell(ft.Text(str(pokemon.ataque))),
            ft.DataCell(ft.Text(str(pokemon.defensa))),
            ft.DataCell(shiny),
        ])

    def recargar(self):
        """Vuelve a pedir los Pokémon al repositorio y rehace las filas.

        Se llamará también después de crear, editar o borrar, para que la tabla
        refleje siempre lo que hay en la base de datos.
        """
        pokemons = pokemon_repo.listar()
        self.tabla.rows = [self._fila(p) for p in pokemons]
        if pokemons:
            self.texto_total.value = f"{len(pokemons)} Pokémon registrados."
        else:
            self.texto_total.value = "Todavía no hay Pokémon. Ejecuta: python -m scripts.seed"
