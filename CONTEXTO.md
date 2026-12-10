# CONTEXTO DEL PROYECTO
(Pega este archivo al inicio de cada conversación con la IA)

## 1. Proyecto
- Nombre: Panel de administración de Pokémon (antes Digimon; cambio autorizado por el profesor)
- Objetivo: CRUD de Pokémon con búsqueda y login, con base de datos y ORM
- Equipo: proyecto en pareja, Bruno (noneabouttalk) y Álvaro (alvaromg34)
- Repositorio: https://github.com/alvaromg34/App_Flet (público)
- Fase actual: Fase 3 - Esqueleto de la interfaz (código hecho y revisado; falta la parte personal de Álvaro y el cierre)
- Última actualización: 2026-12-04

## 2. Versiones (OBLIGATORIO RESPETAR)
- Python: 3.14.10 (Mac, Homebrew, registrado anteriormente) / 3.14.6 (Windows, verificado el 2026-12-03)
- Flet: 1.0 (fijado flet[all]==1.0.5). Verificado por ejecución en .venv de Windows: 1.0.5
- SQLAlchemy: 2.1.9, estilo 2.0 (DeclarativeBase, Mapped, mapped_column, select())
- python-dotenv: 1.2.4
- Base de datos actual: SQLite, archivo pokemon.db en la raíz (ignorado por Git)  |  Futuro: MariaDB/MySQL
- Sistema operativo / editor: macOS y Windows / Visual Studio Code
- Entorno local de Windows: .venv seleccionado; dependencias fijadas instaladas. El Python global tenía Flet 1.1.2 y no se ha modificado.

## 3. PROHIBIDO (sintaxis antigua)
- Flet: ft.app(target=main), ElevatedButton, ft.colors / ft.icons (en minúscula), error_text, page.go, page.open, Dropdown on_change, page.client_storage
- SQLAlchemy: declarative_base(), session.query(), Column() en las clases de modelo (se usa Mapped + mapped_column; Column() solo en las Table() de asociación), sintaxis 1.x
- Si no estás seguro de que algo exista en mi versión, dímelo. No lo inventes.

## 4. Estructura de carpetas

### Actual
```
App_Flet/
├── .gitignore
├── .venv/             # entorno virtual (no se sube)
├── .env               # opcional/local; no hace falta para la fase 3 y no se sube
├── .env.example       # plantilla del .env
├── BITACORA.md
├── CONTEXTO.md
├── PROMPT_ARRANQUE.md
├── app/
│   ├── __init__.py
│   ├── config.py      # lee el .env
│   ├── database.py    # engine, PRAGMA FK, SessionLocal, Base, crear_tablas()
│   ├── models.py      # Usuario, Generacion, Tipo, Movimiento, Pokemon + 2 tablas intermedias
│   ├── principal.py   # AplicacionPrincipal: cabecera, barra y contenedor de sección
│   ├── components/
│   │   ├── __init__.py
│   │   └── barra_navegacion.py  # BarraNavegacion hereda de NavigationRail
│   └── views/
│       ├── __init__.py
│       ├── pokemon_view.py     # PokemonView, sección vacía
│       ├── catalogos_view.py   # CatalogosView, sección vacía
│       └── usuarios_view.py    # UsuariosView, sección vacía
├── scripts/
│   ├── comprobar_conexion.py  # conexión y FK activas
│   └── probar_orm.py          # pruebas del ORM sobre prueba_orm.db
├── docs/
│   ├── fase2_sql_generado.md   # SQL a mano frente al generado (entregable fase 2)
│   ├── modelo_alternativas.md  # alternativas A y B comparadas (fase 1.2)
│   ├── modelo_datos.md         # E/R, relacional y diagramas (Pokémon)
│   └── requisitos.md           # requisitos funcionales (fase 1.1)
├── main.py            # configuración de ventana, añade AplicacionPrincipal y ft.run
├── (pokemon.db, prueba_orm.db)  # bases de datos locales, no se suben
└── requirements.txt   # versiones fijadas
```

### Objetivo (aprobada en la fase 1.3; las carpetas se crean cuando hacen falta)
```
App_Flet/
├── main.py                  # arranque: ft.run y configuración de ventana
├── .env / .env.example      # credenciales (no se sube) / plantilla (sí se sube)
├── .gitignore · requirements.txt · README.md
├── CONTEXTO.md · BITACORA.md · PROMPT_ARRANQUE.md
├── docs/
├── app/
│   ├── config.py            # lee el .env (DATABASE_URL, ECHO_SQL)
│   ├── principal.py         # composición del panel y navegación
│   ├── database.py          # engine, sesiones y Base (DeclarativeBase)
│   ├── models.py            # todos los modelos y tablas intermedias en un archivo
│   ├── repositories/        # las ÚNICAS que hacen consultas
│   │   ├── usuario_repo.py
│   │   ├── pokemon_repo.py      # CRUD + búsqueda, filtros, orden y paginación
│   │   └── catalogo_repo.py     # un solo repositorio para generación, tipo y movimiento
│   ├── services/            # lógica de negocio
│   │   ├── auth_service.py      # login, hash, permisos
│   │   ├── seed_service.py      # inicializar datos (RF6)
│   │   └── api_service.py       # importar API + datos aleatorios (RF7, RF8)
│   ├── views/               # una clase por pantalla (no importan SQLAlchemy)
│   │   ├── login_view.py · pokemon_view.py · pokemon_form.py
│   │   └── catalogos_view.py · usuarios_view.py
│   └── components/          # dialogo_confirmar.py · barra_navegacion.py · paginador.py
├── scripts/crear_admin.py   # primer administrador por consola
├── data/                    # JSON de muestra de PokéAPI (propios, para pruebas sin internet)
└── tests/                   # pruebas de la capa de datos (SQLite en memoria)
```
Flujo: vista → repositorio / servicio → models + sesión → base de datos.

## 5. Modelo de datos
Alternativa A (una tabla por catálogo), versión Pokémon. E/R, relacional y diagramas en docs/modelo_datos.md.

| Tabla | Campos principales | Relaciones |
|-------|--------------------|------------|
| usuario | id, username (UK), nombre, password_hash, rol (admin/usuario), activo | — |
| generacion | id, nombre (UK) | 1:N con pokemon |
| tipo | id, nombre (UK) | N:M con pokemon (pokemon_tipo), 1 o 2 tipos por Pokémon |
| movimiento | id, nombre (UK) | N:M con pokemon (pokemon_movimiento) |
| pokemon | id, nombre (UK), imagen_url, ataque, defensa, shiny, generacion_id (FK), evoluciona_de_id (FK a pokemon, opcional), nivel_evolucion (opcional) | N:1 generacion, N:M tipo, N:M movimiento, autorrelación de evolución (1:N) |
| pokemon_tipo | pokemon_id, tipo_id (PK compuesta) | tabla intermedia |
| pokemon_movimiento | pokemon_id, movimiento_id (PK compuesta) | tabla intermedia |
| *(2.º proyecto)* ejemplar, equipo, equipo_ejemplar | ver docs/modelo_datos.md (el nivel actual va en ejemplar) | usuario 1:N ejemplar, pokemon 1:N ejemplar, equipo N:M ejemplar |

Reglas: nombres únicos; generacion_id obligatorio; no se borra un catálogo en uso (RESTRICT); al borrar un Pokémon se borran sus filas en las tablas intermedias (CASCADE) y sus evoluciones quedan sin preevolución (SET NULL). La app valida: 1 o 2 tipos, rangos de ataque/defensa y nivel de evolución 1-100.

## 6. Decisiones tomadas
- 2026-12-03 Un Pokémon tiene al menos 1 movimiento (E/R (1,N); lo valida la app) - sin movimientos no podría combatir en el segundo proyecto, y al importar siempre se asignan de 2 a 4.
- 2026-12-03 Se elimina PLAN.md - no estaba en la estructura aprobada y repetía CONTEXTO; los pendientes útiles pasan a las secciones 8 y 9.
- 2026-12-03 Fase 3 contrastada con el ZIP flet_ia_alumnos: NavigationRail, Container.content y una clase por sección en su archivo. Se mantienen Pokémon, Catálogos y Usuarios; el login se implementará en fase 7.
- 2026-12-03 main.py solo configura la ventana y añade AplicacionPrincipal; app/principal.py coordina las vistas. Componentes con @ft.control e init(), verificados en Flet 1.0.5. No se usa un sistema de rutas.
- 2026-12-03 Entorno .venv propio en Windows para respetar las versiones fijadas; las vistas de fase 3 no importan la capa de datos.
- 2026-11-30 Flet 1.0 (1.0.5) en lugar de 0.86 - es la rama estable actual y el código de los materiales es compatible con la 1.0.
- 2026-11-30 SQLAlchemy 2.1.9 - última versión 2.x y compatible con Python 3.14; el estilo 2.0 sigue siendo el que se usa.
- 2026-11-30 Versiones exactas en requirements.txt - entorno reproducible y la IA sabe con qué versión trabaja.
- 2026-11-30 Sin anotaciones de tipo, salvo Mapped[...] en los modelos - en SQLAlchemy 2.0 esas anotaciones definen las columnas y son obligatorias.
- 2026-11-30 Repositorio compartido alvaromg34/App_Flet, público - proyecto en pareja; el profesor autoriza que sea público.
- 2026-11-30 Se elimina el README inicial de GitHub - el README.md definitivo se escribirá en la fase 11.
- 2026-11-30 Patrón especie + ejemplar: Digimon = especie (nombre único, valores base); en el segundo proyecto, tabla Ejemplar (usuario + especie + sus estadísticas) - cada usuario tendrá su propio Agumon y la importación sigue sin duplicar.
- ~~2026-11-30 Catálogos: Nivel y Tipo (1:N), Familia y Movimiento (N:M) - un digimon puede tener varias familias y varios movimientos.~~ (sustituida el 2026-12-03)
- 2026-11-30 Movimientos como catálogo y no como texto - se pueden reutilizar, filtrar y usar en las peleas del segundo proyecto.
- 2026-11-30 No se borra un catálogo en uso - evita borrar digimon en cascada por error.
- 2026-11-30 Modelo de datos: alternativa A (una tabla por catálogo) frente a B (catálogo genérico) - la BD garantiza las reglas, cada catálogo puede tener campos propios y encaja con SQLAlchemy; B es el antipatrón «una tabla para todo».
- 2026-11-30 Estructura por capas (views → repositories/services → models) - cambiar de SQLite a MariaDB solo toca el .env.
- 2026-11-30 Un solo catalogo_repo.py para los 4 catálogos - son tablas idénticas (id, nombre); evita duplicar código.
- 2026-11-30 models.py en un solo archivo - son pocas clases y se ven las relaciones de un vistazo.
- 2026-12-03 CAMBIO DE TEMÁTICA: de Digimon a Pokémon (autorizado por el profesor) - se mantienen la arquitectura y la alternativa A; se adaptan las relaciones para que tengan sentido en Pokémon.
- 2026-12-03 Nivel → Generación (1:N) - cada Pokémon pertenece a una generación.
- 2026-12-03 Tipo pasa a N:M (tabla pokemon_tipo), máximo 2 validado en la app - un Pokémon tiene 1 o 2 tipos; mismo patrón que movimientos y filtrar por tipo es una consulta simple (frente a dos FK tipo_principal/tipo_secundario).
- 2026-12-03 Se elimina Familia - era propio de Digimon; en Pokémon el tipo ya cubre esa idea.
- 2026-12-03 Evolución como autorrelación en pokemon (evoluciona_de_id + nivel_evolucion, opcionales; ON DELETE SET NULL) - el nivel al que evoluciona es de la especie; el nivel actual será del ejemplar (2.º proyecto).
- 2026-12-03 Listado de 10 por página, filtros por generación/tipo/shiny y orden por nombre/ataque/defensa.
- 2026-12-03 Base de datos SQLite en pokemon.db (raíz del proyecto); la carpeta digimon_admin se renombrará más adelante.
- 2026-12-03 API: PokéAPI en lugar de la Digimon API; qué datos se toman y cuáles se generan se decide en la fase 10.
- 2026-12-03 config.py dentro de app/ (from app import config) - en el .venv hay un paquete externo llamado «config» que tapaba al nuestro; además se carga el .env con ruta explícita.
- 2026-12-03 Los scripts se ejecutan desde la raíz con python -m scripts.nombre - así Python encuentra el paquete app (y la ruta relativa de pokemon.db apunta a la raíz).
- ~~2026-12-03 passive_deletes en las relaciones de los catálogos (N:M)~~ (sustituida: con la lista cargada el ORM borraba las filas intermedias y se saltaba el RESTRICT)
- 2026-12-03 Tipo.pokemons y Movimiento.pokemons con viewonly=True; Generacion.pokemons con passive_deletes="all" - así siempre decide la BD (RESTRICT), con la lista cargada o sin cargar. Detectado por la revisión de la fase 3 y comprobado (experimento a2 de probar_orm.py).
- 2026-12-03 probar_orm.py usa su propia BD (prueba_orm.db), que borra y recrea en cada ejecución - así las pruebas no tocan pokemon.db.
- ~~2026-12-03 Base de datos SQLite en digimon.db (raíz del proyecto) - ya está ignorado por *.db en el .gitignore.~~ (sustituida el 2026-12-03)
- 2026-12-03 usuario.rol como texto ("admin" / "usuario"), no Enum - más sencillo, igual en SQLite y MariaDB; se valida en el servicio de login.
- 2026-12-03 En la fase 2, password_hash guarda un valor de prueba claramente falso - el hash real se implementa en la fase 7.
- 2026-11-30 Un administrador no puede borrarse ni desactivarse a sí mismo - para no quedarse sin administradores.
- ~~2026-11-30 Listado de 10 por página, filtros por nivel/tipo/familia/shiny y orden por nombre/ataque/defensa.~~ (sustituida el 2026-12-03)

## 7. Convenciones de código
- Nombres en español (dominio) y docstrings en español
- La interfaz (views) NO importa SQLAlchemy: solo usa repositorios
- Una clase por pantalla; componentes reutilizables en app/components
- Credenciales siempre en .env (nunca en el código ni en el chat)
- Sin anotaciones de tipo (`: str`, `-> None`), excepto `Mapped[...]` en los modelos

## 8. Estado actual
- Hecho: fases 0, 1 y 2 cerradas (commits 0736f92 y 48c8ea1). Fase 3: main.py mínimo, app/principal.py (AplicacionPrincipal), BarraNavegacion (NavigationRail) y tres vistas vacías (Pokémon, Catálogos, Usuarios), cada una en su archivo y clase.
- Funciona (comprobado ejecutando, sin ventana): construcción de todos los componentes; sección inicial Pokémon; navegación 1-2-0-2 sin duplicar controles; propiedades e iconos existentes en Flet 1.0.5. Flet 1.0.5 tiene actualización automática al terminar cada evento (comprobado en el paquete).
- Fase 2 revisada: borrar un tipo o movimiento en uso con su lista cargada se saltaba el RESTRICT → corregido con viewonly=True; borrar una preevolución deja sus evoluciones con evoluciona_de = NULL (comprobado).
- Error abierto reproducido con ventana en Windows por la IA el 2026-12-04: `Error displaying NavigationRail: height is unbounded.` La barra no se renderiza y bloquea la prueba de navegación. Persiste tras maximizar; cierre con código 0 sin salida en consola. Las comprobaciones anteriores sin ventana no validaban las restricciones de tamaño del cliente.
- 2026-12-04: git pull --ff-only sin novedades; user.name local fijado a alvaromg34. La IA cambió el texto provisional de PokemonView y documentó su intervención en BITACORA.md. No se acredita como cambio manual del alumno. Borrador de prompt 3.1 preparado, a falta de disponer del cuaderno original para completar sus corchetes exactos.

## 9. Siguiente tarea
- Corregir la altura no acotada de NavigationRail y repetir la prueba gráfica completa. Obtener el cuaderno original; el borrador y las respuestas de estudio de la bitácora no sustituyen la parte personal sin consultar.
- Cerrar la fase 3 (parte de Álvaro): ejecutar la app con ventana (navegar varias veces, redimensionar y cerrar) e indicar si hay algún error real; escribir en la bitácora su prompt 3.1 rellenado; hacer y anotar un cambio a mano; responder sin mirar las dos preguntas del cuaderno (evento y propiedad que cambian la sección; para qué sirve update() teniendo en cuenta la actualización automática de Flet 1.0); reescribir en primera persona sus filas de la bitácora.
- Después: Fase 4 - CRUD de Pokémon (pokemon_repo.py, listado y formulario con validaciones: 1-2 tipos, al menos 1 movimiento).

## 10. Código de referencia
(Pega solo los archivos necesarios para la tarea, completos)
