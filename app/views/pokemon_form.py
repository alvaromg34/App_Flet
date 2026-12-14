"""Formulario de alta y edición de Pokémon en un diálogo (fase 4, ampliado en la fase 5).

El mismo formulario sirve para las dos operaciones: si recibe un Pokémon,
lo edita; si no, crea uno nuevo. Valida los campos antes de llamar al
repositorio y muestra en el propio diálogo los errores de la base de datos.

Fase 5: tipos y movimientos se eligen con casillas (Checkbox), porque un
Pokémon puede tener varios; la preevolución, con un Dropdown (solo una).
Las listas se piden a los repositorios: la vista no toca la base de datos.
"""

import flet as ft

from app.components.estilo import (
    ROJO_OSCURO, boton_principal, boton_secundario, dialogo, estilo_campo, texto_pixel,
)
from app.repositories import catalogo_repo, pokemon_repo
from app.repositories.errores import ErrorDatos

# Rango provisional de las estadísticas base (en los juegos llegan a 255).
# Se revisará en la fase 8 (validaciones).
MINIMO_ESTADISTICA = 1
MAXIMO_ESTADISTICA = 255

# Clave de la opción «no evoluciona de ninguno» en el Dropdown de evolución
SIN_PREEVOLUCION = "0"


class FormularioPokemon:
    """Construye y gestiona el diálogo de alta o edición de un Pokémon."""

    def __init__(self, page, al_guardar, pokemon=None):
        """Crea los campos del formulario y, si se edita, los rellena.

        Parámetros:
            page: la página de Flet, necesaria para abrir y cerrar el diálogo.
            al_guardar: función que se llama con el mensaje de éxito tras guardar
                (la vista la usa para recargar la tabla y avisar al usuario).
            pokemon: el Pokemon que se edita, o None para crear uno nuevo.
        """
        self.page = page
        self.al_guardar = al_guardar
        self.pokemon = pokemon

        self.campo_nombre = ft.TextField(label="Nombre", autofocus=True)
        self.campo_ataque = ft.TextField(label="Ataque", keyboard_type=ft.KeyboardType.NUMBER, expand=True)
        self.campo_defensa = ft.TextField(label="Defensa", keyboard_type=ft.KeyboardType.NUMBER, expand=True)
        self.campo_imagen = ft.TextField(label="URL de la imagen (opcional)")
        self.campo_shiny = ft.Switch(label="Shiny (color especial)")
        self.campo_generacion = ft.Dropdown(
            label="Generación",
            options=[ft.DropdownOption(key=str(g.id), text=g.nombre) for g in catalogo_repo.listar("generacion")],
        )
        self.casillas_tipos = [
            ft.Checkbox(label=t.nombre, data=t.id) for t in catalogo_repo.listar("tipo")
        ]
        self.casillas_movimientos = [
            ft.Checkbox(label=m.nombre, data=m.id) for m in catalogo_repo.listar("movimiento")
        ]
        self.error_tipos = ft.Text(color=ft.Colors.ERROR, size=12)
        self.error_movimientos = ft.Text(color=ft.Colors.ERROR, size=12)

        # Se puede evolucionar de cualquier Pokémon menos de uno mismo
        otros = [p for p in pokemon_repo.listar() if pokemon is None or p.id != pokemon.id]
        self.campo_preevolucion = ft.Dropdown(
            label="Evoluciona de",
            value=SIN_PREEVOLUCION,
            options=[ft.DropdownOption(key=SIN_PREEVOLUCION, text="No evoluciona de ninguno")]
            + [ft.DropdownOption(key=str(p.id), text=p.nombre) for p in otros],
            on_select=self.al_elegir_preevolucion,  # Flet 1.0: on_select, no on_change
            expand=True,
        )
        self.campo_nivel = ft.TextField(
            label="Nivel (opcional)",
            keyboard_type=ft.KeyboardType.NUMBER,
            width=150,
            disabled=True,
        )
        self.texto_error = ft.Text(color=ft.Colors.ERROR)

        if pokemon is not None:
            self.campo_nombre.value = pokemon.nombre
            self.campo_ataque.value = str(pokemon.ataque)
            self.campo_defensa.value = str(pokemon.defensa)
            self.campo_imagen.value = pokemon.imagen_url or ""
            self.campo_shiny.value = pokemon.shiny
            self.campo_generacion.value = str(pokemon.generacion_id)
            ids_tipos = {t.id for t in pokemon.tipos}
            ids_movimientos = {m.id for m in pokemon.movimientos}
            for casilla in self.casillas_tipos:
                casilla.value = casilla.data in ids_tipos
            for casilla in self.casillas_movimientos:
                casilla.value = casilla.data in ids_movimientos
            if pokemon.evoluciona_de_id is not None:
                self.campo_preevolucion.value = str(pokemon.evoluciona_de_id)
                self.campo_nivel.disabled = False
                if pokemon.nivel_evolucion is not None:
                    self.campo_nivel.value = str(pokemon.nivel_evolucion)

        for campo in [self.campo_nombre, self.campo_ataque, self.campo_defensa, self.campo_imagen,
                      self.campo_generacion, self.campo_preevolucion, self.campo_nivel]:
            estilo_campo(campo)

        self.dialogo = dialogo(
            "Editar Pokémon" if pokemon else "Nuevo Pokémon",
            ft.Icons.EDIT if pokemon else ft.Icons.CATCHING_POKEMON,
            ft.Column(
                tight=True,
                width=580,
                scroll=ft.ScrollMode.AUTO,
                spacing=12,
                controls=[
                    self._apartado("Datos"),
                    self.campo_nombre,
                    self.campo_generacion,
                    ft.Row([self.campo_ataque, self.campo_defensa]),
                    self.campo_imagen,
                    self.campo_shiny,
                    self._apartado("Tipos (uno o dos)"),
                    ft.Row(self.casillas_tipos, wrap=True, spacing=0, run_spacing=0),
                    self.error_tipos,
                    self._apartado("Movimientos (al menos uno)"),
                    ft.Row(self.casillas_movimientos, wrap=True, spacing=0, run_spacing=0),
                    self.error_movimientos,
                    self._apartado("Evolución"),
                    ft.Row([self.campo_preevolucion, self.campo_nivel]),
                    self.texto_error,
                ],
            ),
            [
                boton_secundario("Cancelar", self.cancelar),
                boton_principal("Guardar", ft.Icons.SAVE, self.guardar),
            ],
        )

    def _apartado(self, titulo):
        """Título pequeño con letra pixelada que separa las partes del formulario.

        Parámetros:
            titulo: texto del apartado.
        """
        return ft.Container(
            content=texto_pixel(titulo.upper(), size=10, color=ROJO_OSCURO),
            padding=ft.Padding.only(top=6),
            border=ft.Border.only(bottom=ft.BorderSide(2, ROJO_OSCURO)),
        )

    def abrir(self):
        """Muestra el diálogo (Flet 1.0: page.show_dialog, no page.open)."""
        self.page.show_dialog(self.dialogo)

    def cancelar(self, evento):
        """Cierra el diálogo sin guardar.

        Parámetros:
            evento: evento del botón Cancelar (no se usa).
        """
        self.page.pop_dialog()

    def al_elegir_preevolucion(self, evento):
        """Activa el campo de nivel solo si se ha elegido una preevolución.

        Parámetros:
            evento: evento on_select del Dropdown (no se usa).
        """
        sin_preevolucion = self.campo_preevolucion.value == SIN_PREEVOLUCION
        self.campo_nivel.disabled = sin_preevolucion
        if sin_preevolucion:
            self.campo_nivel.value = ""
            self.campo_nivel.error = None
        self.campo_nivel.update()

    def _marcadas(self, casillas):
        """Devuelve los ids de las casillas marcadas.

        Parámetros:
            casillas: lista de Checkbox con el id guardado en data.
        """
        return [casilla.data for casilla in casillas if casilla.value]

    def _nivel(self):
        """Valida el nivel de evolución (opcional, entero entre 1 y 100).

        Devuelve:
            Tupla (válido, nivel): nivel es None si el campo está vacío o desactivado.
        """
        texto = (self.campo_nivel.value or "").strip()
        if self.campo_nivel.disabled or not texto:
            return True, None
        if not texto.isdigit() or not pokemon_repo.NIVEL_MINIMO <= int(texto) <= pokemon_repo.NIVEL_MAXIMO:
            self.campo_nivel.error = f"Entre {pokemon_repo.NIVEL_MINIMO} y {pokemon_repo.NIVEL_MAXIMO}."
            return False, None
        return True, int(texto)

    def _numero(self, campo, nombre):
        """Valida que un campo sea un entero dentro del rango permitido.

        Parámetros:
            campo: el TextField que se valida (se le pone el error si falla).
            nombre: nombre del dato para el mensaje de error.

        Devuelve:
            El número, o None si no es válido.
        """
        texto = (campo.value or "").strip()
        if not texto.isdigit():
            campo.error = f"{nombre} debe ser un número entero."
            return None
        numero = int(texto)
        if not MINIMO_ESTADISTICA <= numero <= MAXIMO_ESTADISTICA:
            campo.error = f"{nombre} debe estar entre {MINIMO_ESTADISTICA} y {MAXIMO_ESTADISTICA}."
            return None
        return numero

    def validar(self):
        """Comprueba los campos y marca los errores en cada uno (errores de validación).

        Devuelve:
            Diccionario con los datos limpios si todo es correcto, o None si hay errores.
        """
        for campo in [self.campo_nombre, self.campo_ataque, self.campo_defensa, self.campo_imagen, self.campo_nivel]:
            campo.error = None
        self.error_tipos.value = ""
        self.error_movimientos.value = ""
        self.campo_generacion.error_text = None  # en Flet 1.0.5 Dropdown usa error_text (TextField usa error)
        self.texto_error.value = ""

        nombre = (self.campo_nombre.value or "").strip()
        if not nombre:
            self.campo_nombre.error = "El nombre es obligatorio."
        ataque = self._numero(self.campo_ataque, "El ataque")
        defensa = self._numero(self.campo_defensa, "La defensa")
        if not self.campo_generacion.value:
            self.campo_generacion.error_text = "Elige una generación."
        imagen = (self.campo_imagen.value or "").strip() or None
        if imagen and not imagen.startswith(("http://", "https://")):
            self.campo_imagen.error = "La URL debe empezar por http:// o https://"
        tipos_ids = self._marcadas(self.casillas_tipos)
        if not 1 <= len(tipos_ids) <= pokemon_repo.MAXIMO_TIPOS:
            self.error_tipos.value = "Marca uno o dos tipos."
        movimientos_ids = self._marcadas(self.casillas_movimientos)
        if not movimientos_ids:
            self.error_movimientos.value = "Marca al menos un movimiento."
        nivel_valido, nivel = self._nivel()

        hay_errores = (
            not nombre or ataque is None or defensa is None
            or not self.campo_generacion.value or self.campo_imagen.error
            or self.error_tipos.value or self.error_movimientos.value or not nivel_valido
        )
        if hay_errores:
            return None
        preevolucion = self.campo_preevolucion.value or SIN_PREEVOLUCION
        return {
            "nombre": nombre,
            "ataque": ataque,
            "defensa": defensa,
            "generacion_id": int(self.campo_generacion.value),
            "imagen_url": imagen,
            "shiny": bool(self.campo_shiny.value),
            "tipos_ids": tipos_ids,
            "movimientos_ids": movimientos_ids,
            "evoluciona_de_id": None if preevolucion == SIN_PREEVOLUCION else int(preevolucion),
            "nivel_evolucion": nivel,
        }

    def guardar(self, evento):
        """Valida, guarda con el repositorio y, si va bien, cierra el diálogo.

        Los errores de validación se ven en cada campo; los de la base de datos
        (p. ej. nombre repetido) en el texto rojo del diálogo, que sigue abierto.

        Parámetros:
            evento: evento del botón Guardar (no se usa).
        """
        datos = self.validar()
        if datos is None:
            return
        try:
            if self.pokemon is None:
                guardado = pokemon_repo.crear(**datos)
                mensaje = f"Pokémon «{guardado.nombre}» creado."
            else:
                guardado = pokemon_repo.actualizar(self.pokemon.id, **datos)
                mensaje = f"Pokémon «{guardado.nombre}» actualizado."
        except ErrorDatos as error:
            self.texto_error.value = str(error)
            return
        self.page.pop_dialog()
        self.al_guardar(mensaje)
