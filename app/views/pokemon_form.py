"""Formulario de alta y edición de Pokémon en un diálogo (fase 4, paso 3).

El mismo formulario sirve para las dos operaciones: si recibe un Pokémon,
lo edita; si no, crea uno nuevo. Valida los campos antes de llamar al
repositorio y muestra en el propio diálogo los errores de la base de datos.
"""

import flet as ft

from app.repositories import catalogo_repo, pokemon_repo
from app.repositories.errores import ErrorDatos

# Rango provisional de las estadísticas base (en los juegos llegan a 255).
# Se revisará en la fase 8 (validaciones).
MINIMO_ESTADISTICA = 1
MAXIMO_ESTADISTICA = 255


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
        self.campo_shiny = ft.Switch(label="Shiny")
        self.campo_generacion = ft.Dropdown(
            label="Generación",
            options=[ft.DropdownOption(key=str(g.id), text=g.nombre) for g in catalogo_repo.listar("generacion")],
        )
        self.texto_error = ft.Text(color=ft.Colors.ERROR)

        if pokemon is not None:
            self.campo_nombre.value = pokemon.nombre
            self.campo_ataque.value = str(pokemon.ataque)
            self.campo_defensa.value = str(pokemon.defensa)
            self.campo_imagen.value = pokemon.imagen_url or ""
            self.campo_shiny.value = pokemon.shiny
            self.campo_generacion.value = str(pokemon.generacion_id)

        self.dialogo = ft.AlertDialog(
            modal=True,
            title=ft.Text("Editar Pokémon" if pokemon else "Nuevo Pokémon"),
            content=ft.Column(
                tight=True,
                width=420,
                controls=[
                    self.campo_nombre,
                    self.campo_generacion,
                    ft.Row([self.campo_ataque, self.campo_defensa]),
                    self.campo_imagen,
                    self.campo_shiny,
                    ft.Text("Los tipos, movimientos y la evolución se añadirán en la fase 5.", size=12, italic=True),
                    self.texto_error,
                ],
            ),
            actions=[
                ft.TextButton(content="Cancelar", on_click=self.cancelar),
                ft.Button(content="Guardar", icon=ft.Icons.SAVE, on_click=self.guardar),
            ],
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
        for campo in [self.campo_nombre, self.campo_ataque, self.campo_defensa, self.campo_imagen]:
            campo.error = None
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

        hay_errores = (
            not nombre or ataque is None or defensa is None
            or not self.campo_generacion.value or self.campo_imagen.error
        )
        if hay_errores:
            return None
        return {
            "nombre": nombre,
            "ataque": ataque,
            "defensa": defensa,
            "generacion_id": int(self.campo_generacion.value),
            "imagen_url": imagen,
            "shiny": bool(self.campo_shiny.value),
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
