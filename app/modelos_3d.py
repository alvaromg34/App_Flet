"""Catálogo local y visor orbital de Pokémon para Flet."""

from pathlib import Path
from zipfile import BadZipFile, ZipFile

import flet as ft


CARPETA_MODELOS_3D = Path(__file__).resolve().parents[1] / "modelos3d"

# Nombre de la especie en el catálogo, en minúsculas.
# Copia aquí únicamente modelos cuyos permisos permitan su uso y distribución.
MODELOS_3D = {
    "charizard": "Charizard/Meshy_AI_Charizard_20261214_texture.fbx",
    "charmander": "Charmander/Meshy_AI_Charmander_20261214_texture.fbx",
    "pikachu": "Pikachu/Meshy_AI_Pikachu_20261210_texture.fbx",
    "squirtle": "Squirtle/Meshy_AI_Squirtle_20261214_texture.fbx",
}


def obtener_modelo_3d(nombre_pokemon):
    """Devuelve la ruta del modelo si está configurado y existe; si no, None."""
    nombre_archivo = MODELOS_3D.get(nombre_pokemon.strip().casefold())
    if nombre_archivo is None:
        return None

    ruta = CARPETA_MODELOS_3D / nombre_archivo
    return ruta if ruta.is_file() else None


def abrir_modelo_3d(page, nombre_pokemon):
    """Muestra el modelo en la página actual, sin lanzar otro programa."""
    modelo = obtener_modelo_3d(nombre_pokemon)
    if modelo is None:
        return False

    try:
        with ZipFile(modelo.with_suffix(".orbita.zip")) as paquete:
            vistas = {(x, z): paquete.read(f"{x}/{z}.webp")
                      for x in range(-90, 91, 15) for z in range(0, 360, 10)}
    except (OSError, BadZipFile, KeyError):
        return False

    altura, giro = 0.0, 0.0
    zoom = zoom_inicial = 1.0
    imagen = ft.Image(src=vistas[0, 0], fit=ft.BoxFit.CONTAIN, gapless_playback=True)

    async def empezar(evento):
        nonlocal zoom_inicial
        zoom_inicial = zoom

    def ampliar(valor):
        nonlocal zoom
        zoom = min(3.0, max(1.0, valor))
        imagen.scale = zoom

    async def arrastrar(evento):
        nonlocal altura, giro
        if evento.pointer_count >= 2:
            ampliar(zoom_inicial * evento.scale)
        else:
            delta = evento.focal_point_delta
            giro = (giro - delta.x * 0.7) % 360
            altura = max(-90, min(90, altura + delta.y * 0.7))
            imagen.src = vistas[round(altura / 15) * 15, round(giro / 10) * 10 % 360]

    async def rueda(evento):
        ampliar(zoom * (1.0015 ** -max(-500, min(500, evento.scroll_delta.y))))

    visor = ft.GestureDetector(
        mouse_cursor=ft.MouseCursor.GRAB,
        on_scale_start=empezar, on_scale_update=arrastrar, on_scroll=rueda,
        content=ft.Container(content=imagen, width=460, height=300,
                             bgcolor=ft.Colors.TRANSPARENT, clip_behavior=ft.ClipBehavior.HARD_EDGE),
    )

    page.show_dialog(ft.AlertDialog(
        title=ft.Text(f"{nombre_pokemon} · Vista 360°"),
        content=ft.Column(
            tight=True,
            width=460,
            controls=[
                visor,
                ft.Text("Arrastra para girar e inclinar. Usa la rueda o pellizca para ampliar."),
            ],
        ),
        actions=[ft.TextButton(content="Cerrar", on_click=lambda e: page.pop_dialog())],
    ))
    return True
