# CONTEXTO DEL PROYECTO
(Pega este archivo al inicio de cada conversación con la IA)

## 1. Proyecto
- Nombre: Panel de administración de Pokémon (antes Digimon; cambio autorizado por el profesor)
- Objetivo: CRUD de Pokémon con búsqueda y login, con base de datos y ORM
- Equipo: proyecto en pareja, Bruno (noneabouttalk) y Álvaro (alvaromg34)
- Repositorio: https://github.com/alvaromg34/App_Flet (público)
- Fase actual: Fase 2 - ORM y SQLite por consola
- Última actualización: 2026-12-03

## 2. Versiones (OBLIGATORIO RESPETAR)
- Python: 3.14.10 (Mac, Homebrew) / 3.14.4 (otro equipo)
- Flet: 1.0 (fijado flet[all]==1.0.5). Versión instalada (pip show flet): 1.0.5
- SQLAlchemy: 2.1.9, estilo 2.0 (DeclarativeBase, Mapped, mapped_column, select())
- python-dotenv: 1.2.4
- Base de datos actual: SQLite, archivo pokemon.db en la raíz (ignorado por Git)  |  Futuro: MariaDB/MySQL
- Sistema operativo / editor: macOS / Visual Studio Code

## 3. PROHIBIDO (sintaxis antigua)
- Flet: ft.app(target=main), ElevatedButton, ft.colors / ft.icons (en minúscula), error_text, page.go, page.open, Dropdown on_change, page.client_storage
- SQLAlchemy: declarative_base(), session.query(), Column() en las clases de modelo (se usa Mapped + mapped_column; Column() solo en las Table() de asociación), sintaxis 1.x
- Si no estás seguro de que algo exista en mi versión, dímelo. No lo inventes.

## 4. Estructura de carpetas

### Actual
```
digimon_admin/
├── .flet/             # la crea flet run (se ignora sola)
├── .gitignore
├── .venv/             # entorno virtual (no se sube)
├── .env               # configuración local (no se sube)
├── .env.example       # plantilla del .env
├── BITACORA.md
├── CONTEXTO.md
├── PROMPT_ARRANQUE.md
├── app/
│   ├── __init__.py
│   ├── config.py      # lee el .env
│   ├── database.py    # engine, PRAGMA FK, SessionLocal, Base, crear_tablas()
│   └── models.py      # Usuario, Generacion, Tipo, Movimiento, Pokemon + 2 tablas intermedias
├── scripts/
│   ├── comprobar_conexion.py  # conexión y FK activas
│   └── probar_orm.py          # pruebas del ORM sobre prueba_orm.db
├── docs/
│   ├── fase2_sql_generado.md   # SQL a mano frente al generado (entregable fase 2)
│   ├── modelo_alternativas.md  # alternativas A y B comparadas (fase 1.2)
│   ├── modelo_datos.md         # E/R, relacional y diagramas (Pokémon)
│   └── requisitos.md           # requisitos funcionales (fase 1.1)
├── main.py            # Hola mundo de Flet (fase 0)
├── (pokemon.db, prueba_orm.db)  # bases de datos locales, no se suben
└── requirements.txt   # versiones fijadas
```

### Objetivo (aprobada en la fase 1.3; las carpetas se crean cuando hacen falta)
```
digimon_admin/
├── main.py                  # arranque: ft.run, ventana y navegación
├── .env / .env.example      # credenciales (no se sube) / plantilla (sí se sube)
├── .gitignore · requirements.txt · README.md
├── CONTEXTO.md · BITACORA.md · PROMPT_ARRANQUE.md
├── docs/
├── app/
│   ├── config.py            # lee el .env (DATABASE_URL, ECHO_SQL)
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
- 2026-12-03 passive_deletes en las relaciones de los catálogos - el ORM no toca los Pokémon al borrar un catálogo y la BD aplica ON DELETE RESTRICT (comprobado: IntegrityError).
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
- Hecho: fase 0, fase 1 (requisitos, modelo, estructura) y fase 2 pasos 1-5: app/config.py, app/database.py, app/models.py (versión Pokémon), scripts/comprobar_conexion.py y scripts/probar_orm.py.
- Funciona: conexión con FK activas; creación de tablas; inserción con relaciones N:M y autorrelación; relaciones en los dos sentidos; consultas (listar, buscar con ilike, JOIN 1:N y N:M, shiny, orden + LIMIT/OFFSET, count), UPDATE, DELETE; RESTRICT al borrar catálogos en uso, CASCADE y SET NULL al borrar un Pokémon (comprobado).
- Errores abiertos: ninguno.

## 9. Siguiente tarea
- Cerrar la fase 2: cambio a mano en el código, preguntas de «Antes de seguir», commit único de la fase.
- Después: Fase 3 - Esqueleto de la interfaz (navegación entre secciones vacías con Flet 1.0).

## 10. Código de referencia
(Pega solo los archivos necesarios para la tarea, completos)
