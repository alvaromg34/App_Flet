# CONTEXTO DEL PROYECTO
(Pega este archivo al inicio de cada conversación con la IA)

## 1. Proyecto
- Nombre: Panel de administración de Digimon
- Objetivo: CRUD de digimones con búsqueda y login, con base de datos y ORM
- Equipo: proyecto en pareja, Bruno (noneabouttalk) y Álvaro (alvaromg34)
- Repositorio: https://github.com/alvaromg34/App_Flet (público)
- Fase actual: Fase 1 - Diseño con la IA
- Última actualización: 2026-11-30

## 2. Versiones (OBLIGATORIO RESPETAR)
- Python: 3.14.10 (Mac, Homebrew) / 3.14.4 (otro equipo)
- Flet: 1.0 (fijado flet[all]==1.0.5). Versión instalada (pip show flet): 1.0.5
- SQLAlchemy: 2.1.9, estilo 2.0 (DeclarativeBase, Mapped, mapped_column, select())
- python-dotenv: 1.2.4
- Base de datos actual: SQLite (todavía sin crear)  |  Futuro: MariaDB/MySQL
- Sistema operativo / editor: macOS / Visual Studio Code

## 3. PROHIBIDO (sintaxis antigua)
- Flet: ft.app(target=main), ElevatedButton, ft.colors / ft.icons (en minúscula), error_text, page.go, page.open, Dropdown on_change, page.client_storage
- SQLAlchemy: declarative_base(), session.query(), Column() sin Mapped, sintaxis 1.x
- Si no estás seguro de que algo exista en mi versión, dímelo. No lo inventes.

## 4. Estructura de carpetas

### Actual
```
digimon_admin/
├── .flet/             # la crea flet run (se ignora sola)
├── .gitignore
├── .venv/             # entorno virtual (no se sube)
├── BITACORA.md
├── CONTEXTO.md
├── PROMPT_ARRANQUE.md
├── docs/
│   ├── modelo_alternativas.md  # alternativas A y B comparadas (fase 1.2)
│   ├── modelo_datos.md         # modelo elegido (fase 1.2)
│   └── requisitos.md           # requisitos funcionales (fase 1.1)
├── main.py            # Hola mundo de Flet (fase 0)
└── requirements.txt   # versiones fijadas
```

### Objetivo (aprobada en la fase 1.3; las carpetas se crean cuando hacen falta)
```
digimon_admin/
├── main.py                  # arranque: ft.run, ventana y navegación
├── config.py                # lee el .env (DATABASE_URL...)
├── .env / .env.example      # credenciales (no se sube) / plantilla (sí se sube)
├── .gitignore · requirements.txt · README.md
├── CONTEXTO.md · BITACORA.md · PROMPT_ARRANQUE.md
├── docs/
├── app/
│   ├── database.py          # engine, sesiones y Base (DeclarativeBase)
│   ├── models.py            # todos los modelos y tablas intermedias en un archivo
│   ├── repositories/        # las ÚNICAS que hacen consultas
│   │   ├── usuario_repo.py
│   │   ├── digimon_repo.py      # CRUD + búsqueda, filtros, orden y paginación
│   │   └── catalogo_repo.py     # un solo repositorio para nivel, tipo, familia y movimiento
│   ├── services/            # lógica de negocio
│   │   ├── auth_service.py      # login, hash, permisos
│   │   ├── seed_service.py      # inicializar datos (RF6)
│   │   └── api_service.py       # importar API + datos aleatorios (RF7, RF8)
│   ├── views/               # una clase por pantalla (no importan SQLAlchemy)
│   │   ├── login_view.py · digimon_view.py · digimon_form.py
│   │   └── catalogos_view.py · usuarios_view.py
│   └── components/          # dialogo_confirmar.py · barra_navegacion.py · paginador.py
├── scripts/crear_admin.py   # primer administrador por consola
├── data/                    # JSON de muestra de la API
└── tests/                   # pruebas de la capa de datos (SQLite en memoria)
```
Flujo: vista → repositorio / servicio → models + sesión → base de datos.

## 5. Modelo de datos
Alternativa A (una tabla por catálogo). Diagrama completo en docs/modelo_datos.md.

| Tabla | Campos principales | Relaciones |
|-------|--------------------|------------|
| usuario | id, username (UK), nombre, password_hash, rol (admin/usuario), activo | — |
| nivel | id, nombre (UK) | 1:N con digimon |
| tipo | id, nombre (UK) | 1:N con digimon |
| familia | id, nombre (UK) | N:M con digimon (digimon_familia) |
| movimiento | id, nombre (UK) | N:M con digimon (digimon_movimiento) |
| digimon | id, nombre (UK), imagen_url, ataque, defensa, shiny, nivel_id (FK), tipo_id (FK) | N:1 nivel, N:1 tipo, N:M familia, N:M movimiento |
| digimon_familia | digimon_id, familia_id (PK compuesta) | tabla intermedia |
| digimon_movimiento | digimon_id, movimiento_id (PK compuesta) | tabla intermedia |
| *(2.º proyecto)* ejemplar, equipo, equipo_ejemplar | ver docs/modelo_datos.md | usuario 1:N ejemplar, digimon 1:N ejemplar, equipo N:M ejemplar |

Reglas: nombres únicos; nivel_id y tipo_id obligatorios; no se borra un catálogo en uso (RESTRICT); al borrar un digimon se borran sus filas en las tablas intermedias.

## 6. Decisiones tomadas
- 2026-11-30 Flet 1.0 (1.0.5) en lugar de 0.86 - es la rama estable actual y el código de los materiales es compatible con la 1.0.
- 2026-11-30 SQLAlchemy 2.1.9 - última versión 2.x y compatible con Python 3.14; el estilo 2.0 sigue siendo el que se usa.
- 2026-11-30 Versiones exactas en requirements.txt - entorno reproducible y la IA sabe con qué versión trabaja.
- 2026-11-30 Sin anotaciones de tipo, salvo Mapped[...] en los modelos - en SQLAlchemy 2.0 esas anotaciones definen las columnas y son obligatorias.
- 2026-11-30 Repositorio compartido alvaromg34/App_Flet, público - proyecto en pareja; el profesor autoriza que sea público.
- 2026-11-30 Se elimina el README inicial de GitHub - el README.md definitivo se escribirá en la fase 11.
- 2026-11-30 Patrón especie + ejemplar: Digimon = especie (nombre único, valores base); en el segundo proyecto, tabla Ejemplar (usuario + especie + sus estadísticas) - cada usuario tendrá su propio Agumon y la importación sigue sin duplicar.
- 2026-11-30 Catálogos: Nivel y Tipo (1:N), Familia y Movimiento (N:M) - un digimon puede tener varias familias y varios movimientos.
- 2026-11-30 Movimientos como catálogo y no como texto - se pueden reutilizar, filtrar y usar en las peleas del segundo proyecto.
- 2026-11-30 No se borra un catálogo en uso - evita borrar digimon en cascada por error.
- 2026-11-30 Modelo de datos: alternativa A (una tabla por catálogo) frente a B (catálogo genérico) - la BD garantiza las reglas, cada catálogo puede tener campos propios y encaja con SQLAlchemy; B es el antipatrón «una tabla para todo».
- 2026-11-30 Estructura por capas (views → repositories/services → models) - cambiar de SQLite a MariaDB solo toca el .env.
- 2026-11-30 Un solo catalogo_repo.py para los 4 catálogos - son tablas idénticas (id, nombre); evita duplicar código.
- 2026-11-30 models.py en un solo archivo - son pocas clases y se ven las relaciones de un vistazo.
- 2026-11-30 Un administrador no puede borrarse ni desactivarse a sí mismo - para no quedarse sin administradores.
- 2026-11-30 Listado de 10 por página, filtros por nivel/tipo/familia/shiny y orden por nombre/ataque/defensa.

## 7. Convenciones de código
- Nombres en español (dominio) y docstrings en español
- La interfaz (views) NO importa SQLAlchemy: solo usa repositorios
- Una clase por pantalla; componentes reutilizables en app/components
- Credenciales siempre en .env (nunca en el código ni en el chat)
- Sin anotaciones de tipo (`: str`, `-> None`), excepto `Mapped[...]` en los modelos

## 8. Estado actual
- Hecho: fase 1 (requisitos en docs/requisitos.md, modelo en docs/modelo_datos.md, estructura aprobada en la sección 4). Fase 0: carpeta del proyecto, entorno .venv (Python 3.14.10), .gitignore, requirements.txt, main.py (Hola mundo), archivos de contexto, repo en GitHub
- Funciona: Hola mundo con flet run; repositorio subido a GitHub
- Errores abiertos: ninguno

## 9. Siguiente tarea
- Fase 2 - ORM y SQLite por consola: config.py + .env, app/database.py, app/models.py (alternativa A) y un script que crea la BD y hace consultas de prueba.

## 10. Código de referencia
(Pega solo los archivos necesarios para la tarea, completos)
