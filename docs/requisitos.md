# Requisitos funcionales · Panel de administración de Digimon

Fase 1 · 1.1 · Decidido por Bruno y Álvaro el 2026-11-30.
Entre paréntesis, el requisito del enunciado al que corresponde.

## A. Acceso y usuarios
1. Se entra con nombre de usuario y contraseña. Las contraseñas se guardan con hash, nunca en claro. Sin iniciar sesión no se accede a ninguna pantalla. (RF1)
2. Solo pueden entrar los usuarios con estado **activo**; si está inactivo, se muestra un mensaje. (RF1)
3. Hay dos roles: **administrador** (puede hacerlo todo) y **usuario** (solo consulta y busca; no crea, modifica ni borra). (RF2)
4. El administrador gestiona los usuarios desde la app: crear, listar, modificar (nombre, rol, estado y contraseña) y eliminar con confirmación. No hay registro público. (RF1, RF2)
5. El primer administrador se crea con un script (`scripts/crear_admin.py`), porque sin él nadie podría entrar. (RF1)
6. *Propuesta, por confirmar:* un administrador no puede borrarse ni desactivarse a sí mismo, para no quedarse sin administradores. (RF9)

## B. Digimon
7. Cada fila es una **especie**: Agumon existe una sola vez (nombre único). (RF3, RF7)
8. Datos de un digimon: nombre, imagen (URL), nivel, tipo, una o varias familias, uno o varios movimientos, ataque, defensa y shiny (sí/no). Ataque, defensa y shiny son los **valores base de la especie**. (RF3, RF4, RF8)
9. El administrador puede crear, consultar, modificar y eliminar digimones; el borrado pide confirmación. (RF3)

## C. Catálogos
10. Catálogos: **Nivel**, **Tipo**, **Familia** y **Movimiento**, gestionados desde la app por el administrador (crear, listar, modificar y borrar). (RF4)
11. Relaciones: un digimon tiene **un** nivel y **un** tipo; puede tener **varias** familias y **varios** movimientos (N:M). (RF4)
12. No se puede borrar un elemento de catálogo que esté en uso; se avisa con un mensaje (p. ej. «No se puede borrar: hay 12 digimon con este nivel»). (RF4, RF9)

## D. Listado, búsqueda y filtros
13. El listado muestra: imagen pequeña, nombre, nivel, tipo, familias, ataque, defensa y una marca si es shiny. (RF5)
14. Búsqueda por nombre (parte del nombre, sin distinguir mayúsculas). (RF5)
15. Filtros combinables entre sí y con la búsqueda: nivel, tipo, familia y «solo shiny». (RF5)
16. Ordenación por nombre, ataque o defensa, ascendente o descendente. (RF5)
17. Paginación de 10 digimon por página. (RF5)

## E. Carga de datos
18. Botón **Inicializar datos** (solo administradores): carga catálogos y digimon de ejemplo con un script propio. Pulsarlo varias veces no duplica nada. (RF6)
19. Botón **Importar desde la API** (solo administradores): trae `name`, `img` y `level` de la Digimon API, con indicador de carga y control de errores de red, sin congelar la ventana y sin duplicar (se identifica por nombre). (RF7)
20. Al importar se generan al azar los datos que la API no trae: tipo, familias, movimientos (de 2 a 4), ataque, defensa y shiny. Las reglas se definen en la fase 10 y se pueden repetir en las pruebas (semilla). (RF8)

## F. Validación
21. Los formularios validan los datos (campos obligatorios, nombre único, ataque y defensa numéricos dentro de un rango que se fijará en la fase 8) y muestran los errores de forma clara. (RF9)

## G. Pensado para el futuro (no se implementa ahora)
22. En el segundo proyecto, cada usuario tendrá sus **propios ejemplares** de una especie (por ejemplo, Bruno y Álvaro con su propio Agumon), cada uno con sus estadísticas y su shiny, generados a partir de los valores base de la especie. Los equipos se formarán con ejemplares: en un equipo no puede repetirse un digimon, pero dos equipos distintos sí pueden tener el mismo. El modelo de datos debe permitirlo sin rehacerse (patrón especie + ejemplar).

## Fuera de alcance
- Registro público de usuarios.
- Despliegue web o móvil.
- Equipos y partidas (segundo proyecto).
