"""Ejecutar con blender -b -P scripts/preparar_vistas_3d.py -- ruta/modelo.fbx.

Prepara las vistas de una órbita de dos ejes. Blender solo se
necesita al añadir o cambiar un modelo, no al abrir la app.
"""

import math
import sys
from pathlib import Path
from shutil import copyfile
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import bpy
from mathutils import Vector


def preparar(modelo):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.wm.fbx_import(filepath=str(modelo))
    escena = bpy.context.scene
    puntos = [
        obj.matrix_world @ Vector(p)
        for obj in escena.objects if obj.type == "MESH"
        for p in obj.bound_box
    ]
    centro = Vector([(min(p[i] for p in puntos) + max(p[i] for p in puntos)) / 2
                     for i in range(3)])
    textura = bpy.data.images.load(str(modelo.with_suffix(".png")))
    for mat in bpy.data.materials:
        if mat.node_tree:
            nodo = mat.node_tree.nodes.new("ShaderNodeTexImage")
            nodo.image = textura
            mat.node_tree.nodes.active = nodo

    bpy.ops.object.camera_add()
    camara = bpy.context.object
    escena.camera = camara
    camara.data.type = "ORTHO"
    camara.data.ortho_scale = 2.2 * max((p - centro).length for p in puntos)
    escena.render.engine = "BLENDER_WORKBENCH"
    escena.display.shading.color_type = "TEXTURE"
    escena.display.shading.light = "STUDIO"
    escena.view_settings.view_transform = "Standard"
    escena.render.film_transparent = True
    escena.render.resolution_x = escena.render.resolution_y = 512
    escena.render.resolution_percentage = 100
    escena.render.image_settings.file_format = "WEBP"
    escena.render.image_settings.quality = 90
    with TemporaryDirectory(dir=modelo.parent) as temporal:
        fotograma = Path(temporal) / "vista.webp"
        paquete = Path(temporal) / "orbita.zip"
        escena.render.filepath = str(fotograma)
        with ZipFile(paquete, "w") as vistas:
            for altura in range(-90, 91, 15):
                inclinacion = math.radians(altura)
                radio = math.cos(inclinacion)
                for giro in range(0, 360, 10):
                    angulo = math.radians(giro)
                    direccion = Vector((radio * math.sin(angulo),
                                        -radio * math.cos(angulo), math.sin(inclinacion)))
                    camara.location = centro + direccion * camara.data.ortho_scale
                    camara.rotation_euler = (math.pi / 2 - inclinacion, 0, angulo)
                    bpy.ops.render.render(write_still=True)
                    vistas.write(fotograma, f"{altura}/{giro}.webp")
        # En Windows, mover el ZIP directamente desde TemporaryDirectory conserva
        # sus permisos privados. La copia intermedia hereda los de la carpeta del FBX.
        salida = modelo.with_suffix(".orbita.zip")
        intermedio = salida.with_suffix(".zip.tmp")
        copyfile(paquete, intermedio)
        intermedio.replace(salida)


if __name__ == "__main__":
    preparar(Path(sys.argv[sys.argv.index("--") + 1]).resolve())
