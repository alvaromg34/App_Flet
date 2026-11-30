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
```
digimon_admin/
├── .flet/             # la crea flet run (se ignora sola)
├── .gitignore
├── .venv/             # entorno virtual (no se sube)
├── BITACORA.md
├── docs/
│   └── requisitos.md  # requisitos funcionales (fase 1)
├── CONTEXTO.md
├── PROMPT_ARRANQUE.md
├── main.py            # Hola mundo de Flet (fase 0)
└── requirements.txt   # versiones fijadas
```

## 5. Modelo de datos
Pendiente (se diseña en la fase 1).

| Tabla | Campos principales | Relaciones |
|-------|--------------------|------------|
| -     | -                  | -          |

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
- 2026-11-30 Listado de 10 por página, filtros por nivel/tipo/familia/shiny y orden por nombre/ataque/defensa.

## 7. Convenciones de código
- Nombres en español (dominio) y docstrings en español
- La interfaz (views) NO importa SQLAlchemy: solo usa repositorios
- Una clase por pantalla; componentes reutilizables en app/components
- Credenciales siempre en .env (nunca en el código ni en el chat)
- Sin anotaciones de tipo (`: str`, `-> None`), excepto `Mapped[...]` en los modelos

## 8. Estado actual
- Hecho: requisitos funcionales (docs/requisitos.md). Fase 0: carpeta del proyecto, entorno .venv (Python 3.14.10), .gitignore, requirements.txt, main.py (Hola mundo), archivos de contexto, repo en GitHub
- Funciona: Hola mundo con flet run; repositorio subido a GitHub
- Errores abiertos: ninguno

## 9. Siguiente tarea
- Fase 1 · 1.2: elegir entre 2 alternativas de modelo de datos (Mermaid) y rellenar la sección 5.
- Después, 1.3: estructura de carpetas.

## 10. Código de referencia
(Pega solo los archivos necesarios para la tarea, completos)
