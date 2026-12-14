"""Sección de catálogos: generaciones, tipos y movimientos (fase 5).

Cada catálogo se muestra en su propia tabla con el mismo patrón que la de
Pokémon: botón «Nuevo», editar y borrar con confirmación. La vista solo habla
con catalogo_repo; no usa SQLAlchemy.
"""

import flet as ft

from app.components.dialogo_confirmar import confirmar
from app.repositories import catalogo_repo
from app.repositories.errores import ErrorDatos


class SeccionCatalogo:
    """Tabla y diálogos de un catálogo concreto. Se usa una vez por catálogo."""

    def __init__(self, catalogo, titulo, vista):
        """Construye la tabla del catálogo y la carga.

        Parámetros:
            catalogo: "generacion", "tipo" o "movimiento".
            titulo: texto de la cabecera (p. ej. «Tipos»).
            vista: la CatalogosView que la contiene (para abrir diálogos y avisar).
        """
        self.catalogo = catalogo
        self.vista = vista
        self.tabla = ft.DataTable(
            column_spacing=16,
            columns=[
                ft.DataColumn(label=ft.Text("Nombre")),
                ft.DataColumn(label=ft.Text("Pokémon"), numeric=True),
                ft.DataColumn(label=ft.Text("Acciones")),
            ],
            rows=[],
        )
        self.control = ft.Column(
            expand=True,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Text(titulo, size=20, weight=ft.FontWeight.BOLD),
                        ft.IconButton(icon=ft.Icons.ADD, tooltip=f"Nuevo en {titulo}", on_click=self.nuevo),
                    ],
                ),
                self.tabla,
            ],
        )
        self.recargar()

    def recargar(self):
        """Pide al repositorio los elementos con su número de usos y rehace las filas."""
        filas = []
        for elemento, usos in catalogo_repo.listar_con_usos(self.catalogo):
            filas.append(ft.DataRow(cells=[
                ft.DataCell(ft.Text(elemento.nombre)),
                ft.DataCell(ft.Text(str(usos))),
                ft.DataCell(ft.Row(spacing=0, controls=[
                    ft.IconButton(icon=ft.Icons.EDIT_OUTLINED, tooltip="Editar", data=elemento, on_click=self.editar),
                    ft.IconButton(icon=ft.Icons.DELETE_OUTLINED, icon_color=ft.Colors.ERROR, tooltip="Borrar",
                                  data=elemento, on_click=self.pedir_borrado),
                ])),
            ]))
        self.tabla.rows = filas

    def _abrir_dialogo(self, elemento=None):
        """Abre el diálogo de alta (elemento=None) o de edición de un elemento.

        Parámetros:
            elemento: el elemento que se edita, o None para crear uno nuevo.
        """
        page = self.vista.page
        campo = ft.TextField(label="Nombre", value=elemento.nombre if elemento else "", autofocus=True)

        def guardar(evento):
            """Guarda con el repositorio; si falla, muestra el error en el campo.

            Parámetros:
                evento: evento del botón Guardar (no se usa).
            """
            try:
                if elemento is None:
                    guardado = catalogo_repo.crear(self.catalogo, campo.value)
                    mensaje = f"«{guardado.nombre}» creado."
                else:
                    guardado = catalogo_repo.actualizar(self.catalogo, elemento.id, campo.value)
                    mensaje = f"«{guardado.nombre}» actualizado."
            except ErrorDatos as error:
                campo.error = str(error)
                return
            page.pop_dialog()
            self.vista.tras_cambio(self, mensaje)

        def cancelar(evento):
            """Cierra el diálogo sin guardar.

            Parámetros:
                evento: evento del botón Cancelar (no se usa).
            """
            page.pop_dialog()

        page.show_dialog(ft.AlertDialog(
            modal=True,
            title=ft.Text("Editar" if elemento else "Nuevo"),
            content=ft.Column(tight=True, width=320, controls=[campo]),
            actions=[
                ft.TextButton(content="Cancelar", on_click=cancelar),
                ft.Button(content="Guardar", icon=ft.Icons.SAVE, on_click=guardar),
            ],
        ))

    def nuevo(self, evento):
        """Abre el diálogo para crear un elemento.

        Parámetros:
            evento: evento del botón «+» (no se usa).
        """
        self._abrir_dialogo()

    def editar(self, evento):
        """Abre el diálogo para editar el elemento de esa fila.

        Parámetros:
            evento: evento del botón; evento.control.data es el elemento.
        """
        self._abrir_dialogo(evento.control.data)

    def pedir_borrado(self, evento):
        """Pide confirmación y borra el elemento si no está en uso.

        Parámetros:
            evento: evento del botón; evento.control.data es el elemento.
        """
        elemento = evento.control.data

        def borrar():
            """Borra con el repositorio y avisa del resultado (o de que está en uso)."""
            try:
                nombre = catalogo_repo.borrar(self.catalogo, elemento.id)
                mensaje = f"«{nombre}» borrado."
            except ErrorDatos as error:
                mensaje = str(error)
            self.vista.tras_cambio(self, mensaje)

        confirmar(self.vista.page, "Borrar", f"¿Seguro que quieres borrar «{elemento.nombre}»?", borrar)


@ft.control
class CatalogosView(ft.Column):
    """Muestra las tablas de generaciones, tipos y movimientos una al lado de otra."""

    def init(self):
        """Crea las tres secciones de catálogo."""
        super().init()  # imprescindible: el init() del control padre prepara su comportamiento (p. ej. que expand funcione)
        self.expand = True
        self.scroll = ft.ScrollMode.AUTO
        self.secciones = [
            SeccionCatalogo("generacion", "Generaciones", self),
            SeccionCatalogo("tipo", "Tipos", self),
            SeccionCatalogo("movimiento", "Movimientos", self),
        ]
        self.controls = [
            ft.Text("Catálogos", size=28, weight=ft.FontWeight.BOLD),
            ft.Text("Un elemento solo se puede borrar si ningún Pokémon lo usa."),
            ft.Row(
                vertical_alignment=ft.CrossAxisAlignment.START,
                controls=[s.control for s in self.secciones],
            ),
        ]

    def recargar(self):
        """Recarga las tres tablas (se llama al entrar en la sección)."""
        for seccion in self.secciones:
            seccion.recargar()

    def tras_cambio(self, seccion, mensaje):
        """Recarga la tabla que ha cambiado, la envía a la ventana y avisa.

        Parámetros:
            seccion: la SeccionCatalogo en la que se ha creado, editado o borrado.
            mensaje: texto del aviso.
        """
        seccion.recargar()
        self.update()  # show_dialog/pop_dialog ya llamaron a update(): no habrá actualización automática
        self.page.show_dialog(ft.SnackBar(content=ft.Text(mensaje)))
