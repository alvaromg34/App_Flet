"""Piezas visuales compartidas: estilo «Pokédex antigua» (fase 5).

Esquinas casi rectas, bordes gruesos oscuros, sombras sin difuminar (como en
los juegos de Game Boy) y una fuente pixelada para los títulos. Reunir aquí
colores, tarjetas y cabeceras hace que todas las secciones se vean iguales y
que, para cambiar el aspecto, baste con tocar un solo archivo.
"""

import flet as ft

ROJO_POKEDEX = "#DC0A2D"
ROJO_OSCURO = "#8B0A1E"
GRIS_CARBON = "#232323"
CREMA = "#F3ECD8"          # fondo de la «pantalla» de la Pokédex
AZUL_LENTE = "#3B9DD6"
RADIO = 4                  # esquinas casi rectas en todo el panel
FUENTE_PIXEL = "Pixel"

# Fuente pixelada de Google Fonts (licencia libre OFL). Si no hay internet,
# Flet usa la fuente normal y la app sigue funcionando.
FUENTES = {
    FUENTE_PIXEL: "https://raw.githubusercontent.com/google/fonts/main/ofl/pressstart2p/PressStart2P-Regular.ttf",
}

# Colores oficiales de cada tipo en los juegos (los que no estén salen en gris).
COLORES_TIPO = {
    "acero": "#B7B7CE", "agua": "#6390F0", "bicho": "#A6B91A", "dragon": "#6F35FC",
    "electrico": "#F7D02C", "fantasma": "#735797", "fuego": "#EE8130", "hada": "#D685AD",
    "hielo": "#96D9D6", "lucha": "#C22E28", "normal": "#A8A77A", "planta": "#7AC74C",
    "psiquico": "#F95587", "roca": "#B6A136", "siniestro": "#705746", "tierra": "#E2BF65",
    "veneno": "#A33EA1", "volador": "#A98FF3",
}
# Tipos con fondo claro, en los que el texto blanco no se leería bien
TIPOS_TEXTO_OSCURO = {"electrico", "hielo", "acero", "tierra"}


def _forma():
    """Forma rectangular con esquinas casi rectas para botones y diálogos."""
    return ft.RoundedRectangleBorder(radius=RADIO)


def aplicar_tema(page):
    """Configura en la página la fuente, los colores y las formas de todo el panel.

    Al ponerlo en el tema, los botones, diálogos y casillas de TODAS las
    pantallas salen cuadrados sin tener que tocarlos uno a uno.

    Parámetros:
        page: la página de Flet.
    """
    page.fonts = FUENTES
    estilo_boton = ft.ButtonStyle(shape=_forma())
    page.theme = ft.Theme(
        color_scheme_seed=ROJO_POKEDEX,
        button_theme=ft.ButtonTheme(style=estilo_boton),
        filled_button_theme=ft.FilledButtonTheme(style=estilo_boton),
        text_button_theme=ft.TextButtonTheme(style=estilo_boton),
        icon_button_theme=ft.IconButtonTheme(style=estilo_boton),
        dialog_theme=ft.DialogTheme(shape=ft.RoundedRectangleBorder(radius=RADIO, side=ft.BorderSide(3, GRIS_CARBON))),
        checkbox_theme=ft.CheckboxTheme(shape=ft.RoundedRectangleBorder(radius=1)),
        snackbar_theme=ft.SnackBarTheme(bgcolor=GRIS_CARBON, shape=_forma(), behavior=ft.SnackBarBehavior.FLOATING),
    )
    page.theme_mode = ft.ThemeMode.LIGHT
    page.bgcolor = ROJO_POKEDEX  # el «cuerpo» rojo de la Pokédex


def texto_pixel(texto, size=14, color=GRIS_CARBON):
    """Texto con la fuente pixelada, para títulos.

    Parámetros:
        texto: lo que se escribe.
        size: tamaño (la fuente pixelada es ancha: con 12-18 basta).
        color: color del texto.
    """
    return ft.Text(texto, font_family=FUENTE_PIXEL, size=size, color=color)


def _clave_tipo(nombre):
    """Convierte el nombre de un tipo en la clave de COLORES_TIPO («Eléctrico» → «electrico»).

    Parámetros:
        nombre: nombre del tipo tal como está en la base de datos.
    """
    clave = nombre.lower().strip()
    for con, sin in zip("áéíóú", "aeiou"):
        clave = clave.replace(con, sin)
    return clave


def chip_tipo(nombre):
    """Etiqueta rectangular con el color del tipo, como en los juegos antiguos.

    Parámetros:
        nombre: nombre del tipo.

    Devuelve:
        Un Container con el texto del tipo.
    """
    clave = _clave_tipo(nombre)
    return ft.Container(
        content=ft.Text(
            nombre.upper(),
            size=11,
            weight=ft.FontWeight.BOLD,
            color=ft.Colors.BLACK_87 if clave in TIPOS_TEXTO_OSCURO else ft.Colors.WHITE,
        ),
        bgcolor=COLORES_TIPO.get(clave, ft.Colors.GREY_500),
        border=ft.Border.all(1.5, GRIS_CARBON),
        border_radius=2,
        padding=ft.Padding.symmetric(horizontal=8, vertical=3),
    )


def tarjeta(contenido, expand=False, padding=20):
    """Panel blanco con borde grueso y sombra «de píxel» (sin difuminar).

    Parámetros:
        contenido: control que se mete dentro.
        expand: True si la tarjeta debe ocupar el espacio libre.
        padding: margen interior.

    Devuelve:
        Un Container con aspecto de panel retro.
    """
    return ft.Container(
        content=contenido,
        expand=expand,
        padding=padding,
        bgcolor=ft.Colors.WHITE,
        border=ft.Border.all(3, GRIS_CARBON),
        border_radius=RADIO,
        shadow=ft.BoxShadow(blur_radius=0, spread_radius=0, color=GRIS_CARBON, offset=ft.Offset(5, 5)),
    )


def cabecera_seccion(titulo, subtitulo, icono, accion=None):
    """Título de una sección con su icono, una explicación y un botón opcional a la derecha.

    Parámetros:
        titulo: nombre de la sección.
        subtitulo: frase corta que explica la sección.
        icono: icono de ft.Icons.
        accion: control opcional (p. ej. el botón «Nuevo Pokémon»).

    Devuelve:
        Una fila con todo colocado.
    """
    controles = [
        ft.Container(
            content=ft.Icon(icono, color=ft.Colors.WHITE, size=26),
            bgcolor=ROJO_POKEDEX,
            border=ft.Border.all(3, GRIS_CARBON),
            border_radius=RADIO,
            padding=8,
        ),
        ft.Column(
            expand=True,
            spacing=6,
            controls=[
                texto_pixel(titulo.upper(), size=18),
                ft.Text(subtitulo, color=ft.Colors.BLACK_54),
            ],
        ),
    ]
    if accion is not None:
        controles.append(accion)
    return ft.Row(controles, spacing=14, vertical_alignment=ft.CrossAxisAlignment.CENTER)


def boton_principal(texto, icono, al_pulsar):
    """Botón rojo con borde oscuro, como los botones físicos de la Pokédex.

    Parámetros:
        texto: texto del botón.
        icono: icono de ft.Icons.
        al_pulsar: función que se llama al pulsarlo.
    """
    return ft.FilledButton(
        content=texto,
        icon=icono,
        on_click=al_pulsar,
        style=ft.ButtonStyle(
            bgcolor=ROJO_POKEDEX,
            shape=ft.RoundedRectangleBorder(radius=RADIO, side=ft.BorderSide(2, GRIS_CARBON)),
        ),
    )


def estilo_tabla(tabla):
    """Aplica el mismo aspecto a todas las tablas: cabecera oscura y líneas finas.

    Parámetros:
        tabla: el ft.DataTable al que se le aplica el estilo.

    Devuelve:
        La misma tabla, para poder usarlo en una sola línea.
    """
    tabla.heading_row_color = GRIS_CARBON
    tabla.heading_text_style = ft.TextStyle(weight=ft.FontWeight.BOLD, color=CREMA)
    tabla.heading_row_height = 44
    tabla.divider_thickness = 1
    tabla.horizontal_lines = ft.BorderSide(1, ft.Colors.BLACK_12)
    tabla.data_row_min_height = 52
    tabla.data_row_max_height = 60
    return tabla


def estilo_campo(campo):
    """Da a un TextField o Dropdown el aspecto del panel: fondo blanco y borde oscuro (rojo al escribir).

    Parámetros:
        campo: el TextField o Dropdown.

    Devuelve:
        El mismo campo, para poder usarlo en una sola línea.
    """
    campo.filled = True
    campo.fill_color = ft.Colors.WHITE
    campo.border_color = GRIS_CARBON
    campo.focused_border_color = ROJO_POKEDEX
    campo.border_width = 2
    campo.focused_border_width = 3
    campo.border_radius = RADIO
    return campo


def boton_secundario(texto, al_pulsar, icono=None):
    """Botón blanco con borde oscuro (para «Cancelar» y acciones secundarias).

    Parámetros:
        texto: texto del botón.
        al_pulsar: función que se llama al pulsarlo.
        icono: icono opcional de ft.Icons.
    """
    return ft.Button(
        content=texto,
        icon=icono,
        on_click=al_pulsar,
        style=ft.ButtonStyle(
            bgcolor=ft.Colors.WHITE,
            color=GRIS_CARBON,
            shape=ft.RoundedRectangleBorder(radius=RADIO, side=ft.BorderSide(2, GRIS_CARBON)),
        ),
    )


def dialogo(titulo, icono, contenido, acciones):
    """Diálogo con el estilo de la Pokédex: barra roja con el título pixelado y fondo crema.

    Todos los diálogos del panel (formularios y confirmaciones) se crean con
    esta función, así se ven iguales.

    Parámetros:
        titulo: texto de la barra superior.
        icono: icono de ft.Icons que va junto al título.
        contenido: control con el cuerpo del diálogo.
        acciones: lista de botones de abajo.

    Devuelve:
        Un ft.AlertDialog modal (se abre con page.show_dialog).
    """
    barra_titulo = ft.Container(
        bgcolor=ROJO_POKEDEX,
        border=ft.Border.only(bottom=ft.BorderSide(3, GRIS_CARBON)),
        padding=ft.Padding.symmetric(horizontal=20, vertical=14),
        content=ft.Row(
            spacing=12,
            controls=[
                ft.Icon(icono, color=ft.Colors.WHITE),
                texto_pixel(titulo.upper(), size=12, color=ft.Colors.WHITE),
            ],
        ),
    )
    return ft.AlertDialog(
        modal=True,  # obliga a elegir: no se cierra pulsando fuera
        bgcolor=CREMA,
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,  # recorta la barra roja a las esquinas del diálogo
        title=barra_titulo,
        title_padding=0,
        content=contenido,
        content_padding=ft.Padding.only(left=24, top=20, right=24, bottom=8),
        actions=acciones,
        actions_padding=ft.Padding.only(left=24, top=8, right=24, bottom=20),
    )
