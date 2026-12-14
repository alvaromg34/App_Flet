"""Compañero animado: un Pokémon que pasea y trepa por la ventana (fase 5, aspecto).

El usuario elige cuál de sus Pokémon le acompaña en el desplegable de la cabecera.

Va en page.overlay, una capa que Flet pinta por encima de toda la app, así
que no descoloca ninguna pantalla. Se mueve cambiando su posición (left y
bottom) y su giro (rotate): con animate_position y animate_rotation, Flet
hace el movimiento suave él solo; nosotros solo damos el destino.
"""

import asyncio
import math
import re

import flet as ft

# Sprites animados en pixel art (Pokémon Negro/Blanco) del repositorio público de PokeAPI.
# Existen para los Pokémon de las generaciones I a V (números 1 a 649).
SPRITE_ANIMADO = (
    "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/"
    "versions/generation-v/black-white/animated/{}.gif"
)
ULTIMO_CON_ANIMACION = 649
NUMERO_PIKACHU = 25
TAMANO = 56
VELOCIDAD = 110        # píxeles por segundo al andar
MARGEN = 16            # distancia a los bordes de la ventana
SUELO = 2              # altura del «suelo» por el que camina


def sprite_de(imagen_url):
    """Elige la imagen del compañero a partir de la imagen guardada del Pokémon.

    Las imágenes de PokeAPI acaban en el número de Pokédex («.../25.png»):
    con ese número se busca la versión animada. Si no hay número, o el
    Pokémon es de una generación sin animación, se usa su imagen normal.

    Parámetros:
        imagen_url: URL de la imagen del Pokémon (puede ser None).

    Devuelve:
        URL de la imagen que llevará el compañero.
    """
    numero = re.search(r"/(\d+)\.(png|gif)$", imagen_url or "")
    if numero and int(numero.group(1)) <= ULTIMO_CON_ANIMACION:
        return SPRITE_ANIMADO.format(numero.group(1))
    return imagen_url or SPRITE_ANIMADO.format(NUMERO_PIKACHU)


@ft.control
class Companero(ft.Container):
    """Pokémon que camina por abajo, trepa por la derecha, baja y vuelve."""

    def init(self):
        """Prepara el sprite y la posición inicial."""
        super().init()  # imprescindible, igual que en el resto de componentes
        self.width = TAMANO
        self.height = TAMANO
        self.left = MARGEN
        self.bottom = SUELO
        self.nombre = "Pikachu"
        self.tooltip = "Tu compañero. Haz clic para saludarlo."
        self.on_click = self.saludar
        self.rotate = ft.Rotate(0, alignment=ft.Alignment.CENTER)
        self.animate_rotation = ft.Animation(500, ft.AnimationCurve.EASE_IN_OUT)
        self.imagen = ft.Image(
            src=SPRITE_ANIMADO.format(NUMERO_PIKACHU),
            width=TAMANO,
            height=TAMANO,
            fit=ft.BoxFit.CONTAIN,
            error_content=ft.Icon(ft.Icons.CATCHING_POKEMON, color=ft.Colors.YELLOW, size=TAMANO - 16),
        )
        self.content = self.imagen
        self.paseando = False

    def cambiar(self, nombre, imagen_url):
        """Cambia el Pokémon que acompaña al usuario (sigue paseando por donde iba).

        Parámetros:
            nombre: nombre del Pokémon elegido.
            imagen_url: URL de su imagen guardada.
        """
        self.nombre = nombre
        self.imagen.src = sprite_de(imagen_url)
        self.update()

    def did_mount(self):
        """Flet la llama cuando el control ya está en pantalla: empieza el paseo."""
        self.paseando = True
        self.page.run_task(self.pasear)

    def will_unmount(self):
        """Flet la llama al quitar el control: para el paseo."""
        self.paseando = False

    def _mirar(self, hacia_derecha):
        """Gira el sprite en horizontal (el original mira a la izquierda).

        Parámetros:
            hacia_derecha: True para que mire a la derecha.
        """
        self.imagen.scale = ft.Scale(scale_x=-1 if hacia_derecha else 1)

    async def _mover(self, milisegundos, curva=ft.AnimationCurve.LINEAR, **posicion):
        """Mueve el compañero a una posición y espera a que termine la animación.

        Parámetros:
            milisegundos: duración del movimiento.
            curva: forma de la animación (lineal al andar, suave al trepar).
            posicion: left y/o bottom de destino.
        """
        self.animate_position = ft.Animation(milisegundos, curva)
        for nombre, valor in posicion.items():
            setattr(self, nombre, valor)
        self.update()
        await asyncio.sleep(milisegundos / 1000)

    async def _girar(self, angulo):
        """Gira el compañero (para trepar por la pared) y espera a que acabe.

        Parámetros:
            angulo: ángulo en radianes (0 = de pie).
        """
        self.rotate = ft.Rotate(angulo, alignment=ft.Alignment.CENTER)
        self.update()
        await asyncio.sleep(0.6)

    async def pasear(self):
        """Bucle del paseo: andar a la derecha, trepar, bajar y volver andando."""
        await asyncio.sleep(2)  # deja que la app termine de cargar
        while self.paseando:
            ancho = self.page.width or 1280
            alto = self.page.height or 820
            derecha = ancho - TAMANO - MARGEN
            recorrido = int((derecha - MARGEN) / VELOCIDAD * 1000)

            self._mirar(hacia_derecha=True)
            await self._mover(recorrido, left=derecha)
            await self._girar(-math.pi / 2)          # se pone de lado contra la pared
            await self._mover(4000, ft.AnimationCurve.EASE_IN_OUT, bottom=alto - 220)
            await asyncio.sleep(1.5)                  # se asoma un momento
            await self._mover(2500, ft.AnimationCurve.EASE_IN, bottom=SUELO)
            await self._girar(0)
            self._mirar(hacia_derecha=False)
            await self._mover(recorrido, left=MARGEN)
            await asyncio.sleep(3)                    # descansa antes de la siguiente vuelta

    def saludar(self, evento):
        """Muestra un saludo al hacer clic en el compañero.

        Parámetros:
            evento: evento del clic (no se usa).
        """
        self.page.show_dialog(ft.SnackBar(content=ft.Text(f"¡{self.nombre} te saluda! ⚡")))
