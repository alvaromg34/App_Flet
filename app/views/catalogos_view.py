"""Sección de catálogos: generaciones, tipos y movimientos (fase 5).

Cada catálogo se muestra en su propia tabla con el mismo patrón que la de
Pokémon: botón «Nuevo», editar y borrar con confirmación. La vista solo habla
con catalogo_repo; no usa SQLAlchemy.
"""

import flet as ft

from app.components.dialogo_confirmar import confirmar
from app.components.estilo import (
    GRIS_CARBON, RADIO, ROJO_POKEDEX, boton_principal, boton_secundario, cabecera_seccion, chip_tipo, dialogo,
    estilo_campo, estilo_tabla, tarjeta, texto_pixel,
)
from app.repositories import catalogo_repo
from app.repositories.errores import ErrorDatos
from app.services import seed_service

# Singular y plural de cada contador que devuelve inicializar_datos()
NOMBRES_CARGA = {
    "generaciones": ("generación", "generaciones"),
    "tipos": ("tipo", "tipos"),
    "movimientos": ("movimiento", "movimientos"),
    "pokemon": ("Pokémon", "Pokémon"),
}

# Título del diálogo de alta, con el género correcto de cada catálogo
TITULO_NUEVO = {"generacion": "Nueva generación", "tipo": "Nuevo tipo", "movimiento": "Nuevo movimiento"}


class SeccionCatalogo:
    """Tabla y diálogos de un catálogo concreto. Se usa una vez por catálogo."""

    def __init__(self, catalogo, titulo, icono, vista):
        """Construye la tarjeta del catálogo (cabecera fija + tabla con scroll) y la carga.

        Parámetros:
            catalogo: "generacion", "tipo" o "movimiento".
            titulo: texto de la cabecera (p. ej. «Tipos»).
            icono: icono de ft.Icons para la cabecera.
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
        estilo_tabla(self.tabla)
        self.texto_cantidad = ft.Text(size=12, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE)
        # La cabecera queda fija y solo la tabla hace scroll: así siempre se ve
        # en qué catálogo está cada botón «+».
        cabecera = ft.Row(
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Icon(icono, color=ROJO_POKEDEX),
                texto_pixel(titulo.upper(), size=11),
                ft.Container(
                    content=self.texto_cantidad,
                    bgcolor=GRIS_CARBON,
                    border_radius=RADIO,
                    padding=ft.Padding.symmetric(horizontal=8, vertical=2),
                ),
                ft.Container(expand=True),
                ft.IconButton(
                    icon=ft.Icons.ADD,
                    icon_color=ft.Colors.WHITE,
                    bgcolor=ROJO_POKEDEX,
                    tooltip=f"Añadir a {titulo}",
                    on_click=self.nuevo,
                ),
            ],
        )
        self.control = tarjeta(
            expand=True,
            padding=16,
            contenido=ft.Column(
                expand=True,
                spacing=8,
                controls=[
                    cabecera,
                    ft.Column([self.tabla], expand=True, scroll=ft.ScrollMode.AUTO),
                ],
            ),
        )
        self.recargar()

    def recargar(self):
        """Pide al repositorio los elementos con su número de usos y rehace las filas."""
        filas = []
        for elemento, usos in catalogo_repo.listar_con_usos(self.catalogo):
            # Los tipos se ven con su color; el resto, como texto normal
            nombre = chip_tipo(elemento.nombre) if self.catalogo == "tipo" else ft.Text(elemento.nombre)
            en_uso = ft.Text(str(usos), weight=ft.FontWeight.BOLD if usos else None,
                             color=None if usos else ft.Colors.ON_SURFACE_VARIANT)
            filas.append(ft.DataRow(cells=[
                ft.DataCell(nombre),
                ft.DataCell(en_uso),
                ft.DataCell(ft.Row(spacing=0, controls=[
                    ft.IconButton(icon=ft.Icons.EDIT_OUTLINED, tooltip="Editar", data=elemento, on_click=self.editar),
                    ft.IconButton(icon=ft.Icons.DELETE_OUTLINED, icon_color=ft.Colors.ERROR, tooltip="Borrar",
                                  data=elemento, on_click=self.pedir_borrado),
                ])),
            ]))
        self.tabla.rows = filas
        self.texto_cantidad.value = str(len(filas))

    def _abrir_dialogo(self, elemento=None):
        """Abre el diálogo de alta (elemento=None) o de edición de un elemento.

        Parámetros:
            elemento: el elemento que se edita, o None para crear uno nuevo.
        """
        page = self.vista.page
        campo = estilo_campo(ft.TextField(label="Nombre", value=elemento.nombre if elemento else "", autofocus=True))

        def guardar(evento):
            """Guarda con el repositorio; si falla, muestra el error en el campo.

            Parámetros:
                evento: evento del botón Guardar (no se usa).
            """
            try:
                if elemento is None:
                    guardado = catalogo_repo.crear(self.catalogo, campo.value)
                    mensaje = f"Se ha creado «{guardado.nombre}»."
                else:
                    guardado = catalogo_repo.actualizar(self.catalogo, elemento.id, campo.value)
                    mensaje = f"Se ha actualizado «{guardado.nombre}»."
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

        titulo = f"Editar {catalogo_repo.NOMBRES[self.catalogo]}" if elemento else TITULO_NUEVO[self.catalogo]
        page.show_dialog(dialogo(
            titulo,
            ft.Icons.EDIT if elemento else ft.Icons.ADD_BOX,
            ft.Column(tight=True, width=340, controls=[campo]),
            [
                boton_secundario("Cancelar", cancelar),
                boton_principal("Guardar", ft.Icons.SAVE, guardar),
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
                mensaje = f"Se ha borrado «{nombre}»."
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
        self.spacing = 20
        self.secciones = [
            SeccionCatalogo("generacion", "Generaciones", ft.Icons.HISTORY_EDU, self),
            SeccionCatalogo("tipo", "Tipos", ft.Icons.LOCAL_FIRE_DEPARTMENT, self),
            SeccionCatalogo("movimiento", "Movimientos", ft.Icons.BOLT, self),
        ]
        self.controls = [
            cabecera_seccion(
                "Catálogos",
                "Un elemento solo se puede borrar si ningún Pokémon lo usa.",
                ft.Icons.CATEGORY,
                boton_principal("Inicializar datos", ft.Icons.AUTO_FIX_HIGH, self.inicializar),
            ),
            ft.Row(
                expand=True,
                spacing=16,
                vertical_alignment=ft.CrossAxisAlignment.STRETCH,
                controls=[s.control for s in self.secciones],
            ),
        ]

    def recargar(self):
        """Recarga las tres tablas (se llama al entrar en la sección)."""
        for seccion in self.secciones:
            seccion.recargar()

    def inicializar(self, evento):
        """Carga los datos de ejemplo que falten (botón «Inicializar datos»).

        Llama al servicio del seed, que es idempotente: si se pulsa varias
        veces, la segunda y siguientes no añaden nada.

        Parámetros:
            evento: evento del botón (no se usa).
        """
        try:
            creados = seed_service.inicializar_datos()
            mensaje = resumen_carga(creados)
        except ErrorDatos as error:
            mensaje = str(error)
        self.recargar()
        self.update()
        self.page.show_dialog(ft.SnackBar(content=ft.Text(mensaje)))

    def tras_cambio(self, seccion, mensaje):
        """Recarga la tabla que ha cambiado, la envía a la ventana y avisa.

        Parámetros:
            seccion: la SeccionCatalogo en la que se ha creado, editado o borrado.
            mensaje: texto del aviso.
        """
        seccion.recargar()
        self.update()  # show_dialog/pop_dialog ya llamaron a update(): no habrá actualización automática
        self.page.show_dialog(ft.SnackBar(content=ft.Text(mensaje)))


def resumen_carga(creados):
    """Convierte los contadores del seed en una frase para el usuario.

    Parámetros:
        creados: diccionario que devuelve seed_service.inicializar_datos().

    Devuelve:
        Por ejemplo «Se han añadido 18 tipos y 7 Pokémon.», o un aviso si no
        se ha añadido nada.
    """
    partes = []
    for clave, cantidad in creados.items():
        if cantidad:
            singular, plural = NOMBRES_CARGA[clave]
            partes.append(f"{cantidad} {singular if cantidad == 1 else plural}")
    if not partes:
        return "Los datos de ejemplo ya estaban cargados: no se ha añadido nada."
    if len(partes) == 1:
        lista = partes[0]
    else:
        lista = ", ".join(partes[:-1]) + " y " + partes[-1]
    verbo = "Se ha añadido" if sum(creados.values()) == 1 else "Se han añadido"
    return f"{verbo} {lista}."

