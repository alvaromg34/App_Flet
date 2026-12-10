# Panel de administración de Pokémon

Aplicación de escritorio con **Flet 1.0** y **SQLAlchemy 2.x** para gestionar un catálogo de Pokémon.
Proyecto de 2.º ASIR · Bruno (noneabouttalk) y Álvaro (alvaromg34).

> README mínimo: se completará en la fase 11 (login, migración a MariaDB, pruebas automáticas…).

## Requisitos

- Python 3.14 (el del sistema de macOS, 3.9, no sirve: Flet 1.0 necesita 3.10 o superior)
- Git

## Instalación (una sola vez)

```bash
git clone https://github.com/alvaromg34/App_Flet.git
cd App_Flet
python3.14 -m venv .venv
source .venv/bin/activate          # Windows: .\.venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env               # Windows: copy .env.example .env
```

El `.env` indica la base de datos (`DATABASE_URL=sqlite:///pokemon.db`). No se sube a Git.

## Cargar los datos iniciales

```bash
python -m scripts.seed
```

Crea 9 generaciones, 18 tipos, 12 movimientos y 7 Pokémon de ejemplo. Se puede ejecutar varias veces: no duplica nada.

## Ejecutar la aplicación

```bash
flet run main.py
```

Ejecuta todos los comandos **desde la raíz del proyecto** y con el entorno virtual activado.

## Scripts de comprobación

| Comando | Qué hace |
|---|---|
| `python -m scripts.comprobar_conexion` | Comprueba la conexión y que las claves foráneas de SQLite están activas |
| `python -m scripts.probar_orm` | Prueba el ORM (tablas, relaciones, consultas y reglas de borrado) sobre `prueba_orm.db` |
| `python -m scripts.probar_repo` | Prueba el repositorio de Pokémon (8 comprobaciones) sobre `prueba_repo.db` |

## Estructura

- `app/models.py` · modelos SQLAlchemy · `app/database.py` · conexión y sesiones · `app/config.py` · lee el `.env`
- `app/repositories/` · las únicas que consultan la base de datos
- `app/services/` · lógica de negocio (datos iniciales)
- `app/views/` y `app/components/` · pantallas y componentes de Flet (no usan SQLAlchemy)
- `docs/` · requisitos, modelo de datos (E/R y relacional) y evidencias
- `CONTEXTO.md` y `BITACORA.md` · contexto para la IA y registro del trabajo con IA
