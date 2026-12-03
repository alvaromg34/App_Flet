# Requisitos funcionales · Panel de administración de Pokémon

Fase 1 · 1.1 · Decidido por Bruno y Álvaro el 2026-11-30.
2026-12-03: el proyecto pasa de Digimon a Pokémon (autorizado por el profesor); se adaptan los requisitos.
Entre paréntesis, el requisito del enunciado al que corresponde.

## A. Acceso y usuarios
1. Se entra con nombre de usuario y contraseña. Las contraseñas se guardan con hash, nunca en claro. Sin iniciar sesión no se accede a ninguna pantalla. (RF1)
2. Solo pueden entrar los usuarios con estado **activo**; si está inactivo, se muestra un mensaje. (RF1)
3. Hay dos roles: **administrador** (puede hacerlo todo) y **usuario** (solo consulta y busca; no crea, modifica ni borra). (RF2)
4. El administrador gestiona los usuarios desde la app: crear, listar, modificar (nombre, rol, estado y contraseña) y eliminar con confirmación. No hay registro público. (RF1, RF2)
5. El primer administrador se crea con un script (`scripts/crear_admin.py`), porque sin él nadie podría entrar. (RF1)
6. Un administrador no puede borrarse ni desactivarse a sí mismo, para no quedarse sin administradores. (RF9)

## B. Pokémon
7. Cada fila es una **especie**: Pikachu existe una sola vez (nombre único). (RF3, RF7)
8. Datos de un Pokémon: nombre, imagen (URL), generación, **1 o 2 tipos**, uno o varios movimientos, ataque, defensa y shiny (sí/no). Ataque, defensa y shiny son los **valores base de la especie**. (RF3, RF4, RF8)
9. **Evolución:** un Pokémon puede evolucionar de otro a un nivel concreto (Charmeleon evoluciona de Charmander al nivel 16). Un Pokémon puede tener varias evoluciones posibles (Eevee). El nivel es opcional, porque algunas evoluciones no son por nivel (piedras). Si se borra un Pokémon, sus evoluciones quedan sin preevolución. (RF3, RF4)
10. El administrador puede crear, consultar, modificar y eliminar Pokémon; el borrado pide confirmación. (RF3)

## C. Catálogos
11. Catálogos: **Generación**, **Tipo** y **Movimiento**, gestionados desde la app por el administrador (crear, listar, modificar y borrar). (RF4)
12. Relaciones: un Pokémon tiene **una** generación (1:N); **1 o 2** tipos (N:M, el máximo de 2 lo valida la app) y **al menos un** movimiento (N:M, lo valida la app). (RF4)
13. No se puede borrar un elemento de catálogo que esté en uso; se avisa con un mensaje (p. ej. «No se puede borrar: hay 12 Pokémon de tipo Fuego»). (RF4, RF9)

## D. Listado, búsqueda y filtros
14. El listado muestra: imagen pequeña, nombre, generación, tipos, ataque, defensa y una marca si es shiny. (RF5)
15. Búsqueda por nombre (parte del nombre, sin distinguir mayúsculas). (RF5)
16. Filtros combinables entre sí y con la búsqueda: generación, tipo y «solo shiny». (RF5)
17. Ordenación por nombre, ataque o defensa, ascendente o descendente. (RF5)
18. Paginación de 10 Pokémon por página. (RF5)

## E. Carga de datos
19. Botón **Inicializar datos** (solo administradores): carga catálogos y Pokémon de ejemplo con un script propio. Pulsarlo varias veces no duplica nada. (RF6)
20. Botón **Importar desde la API** (solo administradores): importa Pokémon de **PokéAPI** (pokeapi.co) con indicador de carga y control de errores de red, sin congelar la ventana y sin duplicar (se identifica por nombre). PokéAPI devuelve un Pokémon por petición, así que las peticiones se harán de forma asíncrona. (RF7)
21. Qué datos se toman de la API y cuáles se generan al azar (p. ej. ataque, defensa, shiny y de 2 a 4 movimientos) se decide en la fase 10. Las reglas de generación se pueden repetir en las pruebas (semilla). (RF8)

## F. Validación
22. Los formularios validan los datos (campos obligatorios, nombre único, 1 o 2 tipos, al menos 1 movimiento, ataque y defensa numéricos dentro de un rango que se fijará en la fase 8, nivel de evolución entre 1 y 100) y muestran los errores de forma clara. (RF9)

## G. Pensado para el futuro (no se implementa ahora)
23. En el segundo proyecto, cada usuario tendrá sus **propios ejemplares** de una especie (por ejemplo, Bruno y Álvaro con su propio Pikachu), cada uno con su **nivel actual**, sus estadísticas y su shiny. Cuando un ejemplar alcance el nivel de evolución de su especie, evolucionará a la especie siguiente. Los equipos se formarán con ejemplares: en un equipo no puede repetirse una especie, pero dos equipos distintos sí pueden tenerla. El modelo de datos debe permitirlo sin rehacerse (patrón especie + ejemplar).

## Fuera de alcance
- Registro público de usuarios.
- Despliegue web o móvil.
- Equipos y partidas (segundo proyecto).
