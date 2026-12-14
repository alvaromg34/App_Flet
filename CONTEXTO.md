# CONTEXTO DEL PROYECTO
(Pega este archivo al inicio de cada conversación con la IA)

## 1. Proyecto
- Nombre: Panel de administración de Pokémon (antes Digimon; cambio autorizado por el profesor)
- Objetivo: CRUD de Pokémon con búsqueda y login, con base de datos y ORM
- Equipo: proyecto en pareja, Bruno (noneabouttalk) y Álvaro (alvaromg34)
- Repositorio: https://github.com/alvaromg34/App_Flet (público)
- Fase actual: Fase 5 cerrada el 2026-12-14 (rama fase-5-catalogos, unida a main). Siguiente: Fase 6 - Búsqueda y filtros. La parte personal de Álvaro de la fase 3 sigue pendiente
- Última actualización: 2026-12-14

## 2. Versiones (OBLIGATORIO RESPETAR)
- Python: 3.14.10 (Mac de Bruno, verificado el 2026-12-10) / 3.14.6 (Windows de Álvaro, verificado el 2026-12-03)
- Flet: 1.0 (fijado flet[all]==1.0.5). Verificado por ejecución en .venv de Windows: 1.0.5
- SQLAlchemy: 2.1.9, estilo 2.0 (DeclarativeBase, Mapped, mapped_column, select())
- python-dotenv: 1.2.4
- Base de datos actual: SQLite, archivo pokemon.db en la raíz (ignorado por Git)  |  Futuro: MariaDB/MySQL
- Sistema operativo / editor: macOS y Windows / Visual Studio Code
- Entorno local de Windows: .venv seleccionado; dependencias fijadas instaladas. El Python global tenía Flet 1.1.2 y no se ha modificado.

## 3. PROHIBIDO (sintaxis antigua)
- Flet: ft.app(target=main), ElevatedButton, ft.colors / ft.icons (en minúscula), TextField(error_text=...) (se usa error=), page.go, page.open, Dropdown on_change, page.client_storage
- Ojo: en Flet 1.0.5 Dropdown NO tiene error; su error se muestra con error_text (comprobado en el paquete)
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
├── README.md          # cómo instalar y ejecutar el proyecto (se completa en la fase 11)
├── app/
│   ├── __init__.py
│   ├── config.py      # lee el .env
│   ├── database.py    # engine, PRAGMA FK, SessionLocal, Base, crear_tablas()
│   ├── models.py      # Usuario, Generacion, Tipo, Movimiento, Pokemon + 2 tablas intermedias
│   ├── principal.py   # AplicacionPrincipal: cabecera Pokédex, selector de compañero, barra y «pantalla» de sección
│   ├── repositories/
│   │   ├── __init__.py
│   │   ├── catalogo_repo.py # listar, listar_con_usos (1 consulta con GROUP BY), contar_usos, crear, actualizar, borrar
│   │   ├── errores.py       # ErrorDatos: errores de BD con mensaje para el usuario
│   │   ├── pokemon_repo.py  # listar, obtener, crear, actualizar (con tipos, movimientos y evolución), borrar
│   │   └── texto.py         # normalizar(): compara nombres sin mayúsculas, tildes ni espacios dobles
│   ├── services/
│   │   ├── __init__.py
│   │   └── seed_service.py  # inicializar_datos(): catálogos y Pokémon de ejemplo, idempotente (una transacción)
│   ├── components/
│   │   ├── __init__.py
│   │   ├── barra_navegacion.py  # BarraNavegacion hereda de NavigationRail
│   │   ├── companero.py         # Companero: Pokémon animado en page.overlay que pasea y trepa
│   │   ├── dialogo_confirmar.py # confirmar(page, titulo, mensaje, al_confirmar): diálogo reutilizable
│   │   └── estilo.py            # estilo «Pokédex antigua»: aplicar_tema, tarjeta, dialogo, chip_tipo, botones...
│   └── views/
│       ├── __init__.py
│       ├── pokemon_view.py     # PokemonView: DataTable, botón Nuevo, editar y borrar por fila
│       ├── pokemon_form.py     # FormularioPokemon: alta y edición con tipos (Checkbox), movimientos y evolución (Dropdown on_select)
│       ├── catalogos_view.py   # CatalogosView: 3 paneles (SeccionCatalogo) + botón «Inicializar datos»
│       └── usuarios_view.py    # UsuariosView, sección provisional («Pokeparada Siguiente...»)
├── scripts/
│   ├── comprobar_conexion.py  # conexión y FK activas
│   ├── probar_orm.py          # pruebas del ORM sobre prueba_orm.db
│   ├── probar_repo.py         # pruebas del repositorio de Pokémon (19 comprobaciones, incluidas reglas de tipos y evolución)
│   ├── probar_catalogos.py    # pruebas del repositorio de catálogos (20 comprobaciones)
│   ├── probar_seed.py         # pruebas de idempotencia del seed (8 comprobaciones)
│   └── seed.py                # carga los datos iniciales en pokemon.db (idempotente)
├── docs/
│   ├── fase2_salida_probar_orm.txt  # salida real de probar_orm.py (evidencia fase 2)
│   ├── fase2_sql_generado.md   # SQL a mano frente al generado (entregable fase 2)
│   ├── modelo_alternativas.md  # alternativas A y B comparadas (fase 1.2)
│   ├── modelo_datos.md         # E/R, relacional y diagramas (Pokémon)
│   └── requisitos.md           # requisitos funcionales (fase 1.1)
├── main.py            # configuración de ventana, añade AplicacionPrincipal y ft.run
├── (pokemon.db y prueba_*.db)  # bases de datos locales, no se suben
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
- 2026-12-10 Todo init() de un componente propio empieza con super().init() - sin él el control padre no se inicializa (en Column/Row deja de funcionar expand).
- 2026-12-10 seed_service.py adelantado al paso 2 (generaciones, 18 tipos, 12 movimientos y 7 Pokémon de ejemplo) - hacía falta tener datos para ver el listado; es idempotente (busca por nombre antes de crear) y lo usará el botón «Inicializar datos» de la fase 5.
- 2026-12-10 main.py llama a crear_tablas() al arrancar - con una base de datos nueva las vistas no fallan al consultar.
- 2026-12-10 Borrado con diálogo de confirmación reutilizable (components/dialogo_confirmar.py, modal) y SnackBar con el resultado; si el Pokémon ya no existe, se avisa sin romper la app.
- 2026-12-14 Fase 5 en la rama fase-5-catalogos; se une a main cuando todo funcione (cuaderno, Anexo C sección 10).
- 2026-12-14 Nombres únicos sin distinguir mayúsculas, tildes ni espacios (texto.normalizar) en catálogos, Pokémon y seed - el UNIQUE de la BD compara el texto exacto y dejaba «Psíquico» y «psiquico». Se compara en Python porque las tablas son pequeñas; mejora pendiente (fase 8 o 9): columna nombre_clave normalizada con UNIQUE, para que lo garantice la BD sin traer todos los nombres.
- 2026-12-14 El mismo nombre sí puede repetirse en catálogos distintos (tipo «Acero» y generación «Acero») - son tablas distintas.
- 2026-12-14 Tipos y movimientos con Checkbox (varios); evolución con Dropdown + on_select que activa el nivel. Reglas en pokemon_repo: 1-2 tipos, mín. 1 movimiento, nivel 1-100 solo con preevolución, no evolucionar de sí mismo ni ciclos.
- 2026-12-14 Nivel de evolución opcional aunque haya preevolución - hay evoluciones por piedra o intercambio (modelo de la fase 2).
- 2026-12-14 Botón «Inicializar datos» en Catálogos: llama a seed_service (la vista no toca la BD) y resume lo añadido; todo el seed en una transacción.
- 2026-12-14 Estilo «Pokédex antigua» centralizado en components/estilo.py y en el tema de la página (aplicar_tema) - todas las pantallas iguales y se cambia desde un sitio. Fuente Press Start 2P (Google Fonts, OFL) por URL; sin internet se usa la normal.
- 2026-12-14 Compañero animado en page.overlay (no descoloca las pantallas); se elige en la cabecera entre los Pokémon con imagen; sprite animado de PokeAPI por número de Pokédex (gen. I-V), si no la imagen normal.
- 2026-12-14 Catálogos en una sola pantalla con 3 tablas (SeccionCatalogo, clase normal reutilizada 3 veces) - mismo patrón que Pokémon: Nuevo, editar y borrar con confirmación.
- 2026-12-14 La columna «Pokémon» de los catálogos sale de listar_con_usos: una sola consulta LEFT JOIN + GROUP BY, no un COUNT por fila (trampa del cuaderno).
- 2026-12-14 Borrar un catálogo en uso: el repositorio cuenta antes los usos y da un mensaje claro («3 Pokémon lo usan»); el RESTRICT de la BD queda como red de seguridad.
- 2026-12-14 Al cambiar de sección se llama a recargar() de la vista - lo cambiado en una sección (renombrar un tipo) se ve en la otra.
- 2026-12-10 Tras guardar se llama a self.update() en la vista - la actualización automática de Flet 1.0 se omite si en el evento ya se llamó a update() (page.show_dialog/pop_dialog lo hacen), y la tabla no se refrescaba (comprobado en flet/messaging/session.py).
- 2026-12-10 config.py convierte la ruta relativa de SQLite en absoluta desde la raíz del proyecto - «flet run» arranca la app con la carpeta de trabajo en .flet/storage/data y creaba allí otra pokemon.db vacía (comprobado en flet_cli/commands/run.py).
- 2026-12-10 Un solo formulario (FormularioPokemon) para crear y editar: si recibe un Pokémon lo edita, si no crea uno - evita duplicar código. Es una clase normal que construye un AlertDialog (no un @ft.control), porque guarda objetos del modelo que no deben enviarse a la ventana.
- 2026-12-10 Rango provisional de ataque y defensa: 1-255 (máximo de los juegos) - se revisará en la fase 8.
- 2026-12-10 Errores de validación en cada campo (TextField.error / Dropdown.error_text); errores de BD (ErrorDatos) en un texto rojo dentro del diálogo, que no se cierra; éxito con SnackBar mediante page.show_dialog.
- 2026-12-10 catalogo_repo recibe el nombre del catálogo ("generacion", "tipo", "movimiento") - las vistas no importan los modelos.
- 2026-12-10 Fase 4: el Dropdown de generación entra ya en el formulario, con un seed.py mínimo (9 generaciones) - generacion_id es obligatorio; tipos, movimientos y evolución llegan en la fase 5.
- 2026-12-10 Los repositorios devuelven objetos del modelo con sus relaciones precargadas (selectinload) - la vista puede usarlas con la sesión cerrada, sin DetachedInstanceError ni una consulta por fila.
- 2026-12-10 Validación: la vista valida el formulario (vacíos, números, rangos) con error=; el repositorio comprueba el nombre único y traduce IntegrityError a ErrorDatos con un mensaje para el usuario.
- 2026-12-10 Una sesión por operación del repositorio (with SessionLocal() as session) - transacciones cortas; crear/actualizar devuelven el objeto releído con obtener().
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
- 2026-12-10 README.md mínimo adelantado (instalar, cargar datos, ejecutar y scripts) - para que el compañero o el profesor puedan ejecutar el proyecto ya; se completa en la fase 11.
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
- Hecho: fases 0 a 5 cerradas. Fase 5: CRUD de generaciones, tipos y movimientos; formulario de Pokémon con tipos, movimientos y evolución; botón «Inicializar datos» idempotente; estilo visual Pokédex y compañero animado.
- Funciona (comprobado el 2026-12-14): probar_repo (19 OK), probar_catalogos (20 OK), probar_seed (8 OK); en la ventana, CRUD de Pokémon y catálogos, duplicados bloqueados, borrado de catálogos en uso bloqueado e «Inicializar datos» sin duplicar.
- Limitaciones conocidas: sin búsqueda, filtros ni paginación (fase 6); la sección Usuarios es provisional (fase 7); la comprobación de nombres repetidos trae los nombres a Python (ver decisión del 2026-12-14).
- Pendiente de Bruno: responder sin mirar las preguntas de «Antes de seguir» de la fase 5 (están explicadas en la bitácora).
- Pendiente de Álvaro (fase 3): cambio a mano propio, respuestas sin consultar y contrastar su prompt 3.1 con el cuaderno.

## 9. Siguiente tarea
- Fase 6 - Búsqueda y filtros (rama fase-6-busqueda): búsqueda por nombre parcial sin distinguir mayúsculas, filtros combinables por generación, tipo y shiny, ordenación por nombre/ataque/defensa, paginación de 10 y contador de resultados. Todo resuelto en la base de datos (where, ilike, order_by, limit/offset, func.count) dentro de pokemon_repo, nunca filtrando en Python ni concatenando texto en el SQL.

## 10. Código de referencia
(Pega solo los archivos necesarios para la tarea, completos)
