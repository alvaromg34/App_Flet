# Modelo de datos · Panel de administración de Digimon

Fase 1 · 1.2 · Elegida la **alternativa A (una tabla por catálogo)** el 2026-11-30.
Comparación con la alternativa descartada en `modelo_alternativas.md`.

## Diagrama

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

## Relaciones

| Relación | Cardinalidad | Cómo se implementa |
|---|---|---|
| Nivel → Digimon | 1:N (un nivel, muchos digimon; un digimon, un nivel) | FK `digimon.nivel_id` |
| Tipo → Digimon | 1:N | FK `digimon.tipo_id` |
| Digimon ↔ Familia | N:M (un digimon, varias familias; una familia, muchos digimon) | Tabla intermedia `digimon_familia` con PK compuesta |
| Digimon ↔ Movimiento | N:M | Tabla intermedia `digimon_movimiento` con PK compuesta |
| Usuario | Sin relación con digimon en este proyecto | (se relacionará con ejemplar y equipo en el segundo proyecto) |

## Reglas que garantiza la base de datos

- `usuario.username`, `digimon.nombre` y el `nombre` de cada catálogo son **únicos**.
- `digimon.nivel_id` y `digimon.tipo_id` son **obligatorios** (NOT NULL).
- Borrar un nivel o un tipo con digimon asignados **no se permite** (`ON DELETE RESTRICT`). La app avisa con un mensaje.
- Borrar una familia o un movimiento en uso tampoco se permite: la app comprueba antes si aparece en la tabla intermedia.
- Borrar un digimon borra también sus filas en `digimon_familia` y `digimon_movimiento` (no tiene sentido que queden huérfanas).
- Se revisará en la fase 10 (casos límite de la API) si `imagen_url` puede quedar vacía.

## Preparado para el segundo proyecto (no se implementa ahora)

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

`UNIQUE(equipo_id, digimon_id)` impide dos digimon de la misma especie en un equipo aunque sean ejemplares distintos.

## Por qué la alternativa A

- Las reglas (un solo nivel y un solo tipo, no borrar catálogos en uso) las garantiza la propia base de datos, no el código.
- Cada catálogo puede tener campos propios más adelante (p. ej. `potencia` en movimiento para las peleas).
- Filtros sencillos y relaciones naturales en SQLAlchemy: `digimon.nivel` es un objeto y `digimon.familias` una lista.
- La alternativa B (catálogo genérico) ahorra tablas pero deja esas reglas en manos del código y es un antipatrón conocido.
