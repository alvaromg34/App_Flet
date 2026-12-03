# Fase 1 · 1.2 · Alternativas de modelo de datos

> Comparación hecha el 2026-11-30, cuando el proyecto era de **Digimon**. El 2026-12-03 el proyecto pasó a Pokémon: la decisión (alternativa A, una tabla por catálogo) se mantiene; el modelo actual está en `modelo_datos.md`.

Dos formas de guardar los catálogos (nivel, tipo, familia y movimiento). Las dos comparten las tablas `usuario` y `digimon`.
Al final, la parte común preparada para el segundo proyecto (ejemplares y equipos).

## Alternativa A · Una tabla por catálogo

```mermaid
erDiagram
    NIVEL ||--o{ DIGIMON : "clasifica"
    TIPO ||--o{ DIGIMON : "clasifica"
    DIGIMON ||--o{ DIGIMON_FAMILIA : "pertenece"
    FAMILIA ||--o{ DIGIMON_FAMILIA : "agrupa"
    DIGIMON ||--o{ DIGIMON_MOVIMIENTO : "conoce"
    MOVIMIENTO ||--o{ DIGIMON_MOVIMIENTO : "lo usan"

    USUARIO {
        int id PK
        string username UK
        string nombre
        string password_hash
        string rol "admin o usuario"
        bool activo
    }
    DIGIMON {
        int id PK
        string nombre UK
        string imagen_url
        int ataque "valor base"
        int defensa "valor base"
        bool shiny
        int nivel_id FK
        int tipo_id FK
    }
    NIVEL {
        int id PK
        string nombre UK
    }
    TIPO {
        int id PK
        string nombre UK
    }
    FAMILIA {
        int id PK
        string nombre UK
    }
    MOVIMIENTO {
        int id PK
        string nombre UK
    }
    DIGIMON_FAMILIA {
        int digimon_id PK,FK
        int familia_id PK,FK
    }
    DIGIMON_MOVIMIENTO {
        int digimon_id PK,FK
        int movimiento_id PK,FK
    }
```

| Ventajas | Desventajas |
|---|---|
| La base de datos garantiza las reglas: un digimon tiene un solo nivel y un solo tipo (FK en `digimon`), y `nivel_id` no puede apuntar a una familia. | Más tablas (8) y más clases en `models.py`. |
| Cada catálogo puede tener campos propios más adelante (p. ej. `potencia` en movimiento para las peleas). | Añadir un catálogo nuevo supone crear otra tabla. |
| Consultas y filtros sencillos: `WHERE nivel_id = 3`. | |
| Encaja directamente con SQLAlchemy: `digimon.nivel` (objeto) y `digimon.familias` (lista). | |
| «No borrar un catálogo en uso» lo hace la propia FK (`ON DELETE RESTRICT`). | |

## Alternativa B · Un catálogo genérico

```mermaid
erDiagram
    DIGIMON ||--o{ DIGIMON_CATALOGO : "tiene"
    CATALOGO ||--o{ DIGIMON_CATALOGO : "asignado a"

    USUARIO {
        int id PK
        string username UK
        string nombre
        string password_hash
        string rol "admin o usuario"
        bool activo
    }
    DIGIMON {
        int id PK
        string nombre UK
        string imagen_url
        int ataque "valor base"
        int defensa "valor base"
        bool shiny
    }
    CATALOGO {
        int id PK
        string clase "nivel, tipo, familia o movimiento"
        string nombre "único junto con clase"
    }
    DIGIMON_CATALOGO {
        int digimon_id PK,FK
        int catalogo_id PK,FK
    }
```

| Ventajas | Desventajas |
|---|---|
| Solo 4 tablas. | La base de datos **no** puede impedir que un digimon tenga dos niveles o ninguno: hay que controlarlo en el código. |
| Añadir un catálogo nuevo no requiere tablas nuevas (solo otro valor en `clase`). | Nada impide asignar como «nivel» una fila que en realidad es una familia. |
| Una sola pantalla de gestión de catálogos. | Los catálogos no pueden tener campos propios (la potencia de un movimiento no tiene sitio). |
| | Consultas y filtros más complejos (cada filtro es otro JOIN con condición sobre `clase`). |
| | Es un antipatrón conocido («una tabla para todo»): difícil de defender en la explicación. |

## Parte común · Preparado para el segundo proyecto (no se implementa ahora)

Se añade encima del modelo elegido sin cambiar nada de lo anterior.

```mermaid
erDiagram
    USUARIO ||--o{ EJEMPLAR : "posee"
    DIGIMON ||--o{ EJEMPLAR : "es de la especie"
    USUARIO ||--o{ EQUIPO : "forma"
    EQUIPO ||--o{ EQUIPO_EJEMPLAR : "incluye"
    EJEMPLAR ||--o{ EQUIPO_EJEMPLAR : "está en"

    EJEMPLAR {
        int id PK
        int usuario_id FK
        int digimon_id FK "especie"
        int ataque "propio"
        int defensa "propio"
        bool shiny "propio"
    }
    EQUIPO {
        int id PK
        int usuario_id FK
        string nombre
    }
    EQUIPO_EJEMPLAR {
        int equipo_id PK,FK
        int ejemplar_id PK,FK
        int digimon_id FK "UNIQUE con equipo_id"
    }
```

`UNIQUE(equipo_id, digimon_id)` impide tener dos Agumon en el mismo equipo aunque sean ejemplares distintos; dos equipos distintos sí pueden tener Agumon.
