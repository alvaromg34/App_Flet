# Modelo de datos · Panel de administración de Pokémon

Fase 1 · 1.2 · Elegida la **alternativa A (una tabla por catálogo)** el 2026-11-30 (comparación en `modelo_alternativas.md`).
2026-12-03: adaptado de Digimon a Pokémon. Cambios: nivel → generación; el tipo pasa a N:M (1 o 2 tipos);
se elimina familia; se añade la evolución como autorrelación.

## 1. Modelo entidad-relación (conceptual)

Entidades, atributos y relaciones, **sin** claves foráneas ni tablas intermedias: eso aparece al pasar al modelo relacional.

```mermaid
erDiagram
    GENERACION ||--o{ POKEMON : "introduce"
    POKEMON }o--o{ TIPO : "es de"
    POKEMON }o--o{ MOVIMIENTO : "conoce"
    POKEMON |o--o{ POKEMON : "evoluciona en"

    USUARIO {
        int id PK
        string username
        string nombre
        string password_hash
        string rol
        bool activo
    }
    POKEMON {
        int id PK
        string nombre
        string imagen_url
        int ataque
        int defensa
        bool shiny
    }
    GENERACION {
        int id PK
        string nombre
    }
    TIPO {
        int id PK
        string nombre
    }
    MOVIMIENTO {
        int id PK
        string nombre
    }
```

| Relación | Entidades | Cardinalidad | Participación (mín., máx.) |
|---|---|---|---|
| Introduce | GENERACION – POKEMON | 1:N | Un Pokémon es de (1,1) generación; una generación tiene (0,N) Pokémon |
| Es de | POKEMON – TIPO | N:M | Un Pokémon tiene (1,2) tipos; un tipo tiene (0,N) Pokémon |
| Conoce | POKEMON – MOVIMIENTO | N:M | Un Pokémon tiene (1,N) movimientos; un movimiento lo tienen (0,N) Pokémon |
| Evoluciona en | POKEMON – POKEMON (reflexiva) | 1:N | Un Pokémon evoluciona de (0,1) Pokémon; puede evolucionar en (0,N) Pokémon. Atributo de la relación: **nivel de evolución** |

USUARIO no se relaciona con ninguna entidad en este proyecto (en el segundo proyecto se relacionará con EJEMPLAR y EQUIPO).

## 2. Paso del E/R al modelo relacional

- **Cada entidad → una tabla**, con su identificador como clave primaria.
- **Relación 1:N → clave foránea en el lado N.** Por eso `generacion_id` va dentro de `pokemon`.
- **Relación reflexiva 1:N → clave foránea a la misma tabla.** Por eso `pokemon` tiene `evoluciona_de_id`, y el atributo de la relación (`nivel_evolucion`) viaja con ella.
- **Relación N:M → tabla nueva** cuya clave primaria está formada por las claves foráneas de las dos entidades. Por eso aparecen `pokemon_tipo` y `pokemon_movimiento`.
- El máximo de 2 tipos y el mínimo de 1 movimiento no se pueden expresar con claves: los valida la aplicación.

## 3. Modelo relacional (notación textual)

Convención: **negrita** = clave primaria; *cursiva* = clave foránea; UK = único.

- USUARIO(**id**, username, nombre, password_hash, rol, activo)
  - UK: username
- GENERACION(**id**, nombre)
  - UK: nombre
- TIPO(**id**, nombre)
  - UK: nombre
- MOVIMIENTO(**id**, nombre)
  - UK: nombre
- POKEMON(**id**, nombre, imagen_url, ataque, defensa, shiny, *generacion_id*, *evoluciona_de_id*, nivel_evolucion)
  - UK: nombre
  - FK: generacion_id → GENERACION(id), NOT NULL, ON DELETE RESTRICT
  - FK: evoluciona_de_id → POKEMON(id), admite NULL, ON DELETE SET NULL
- POKEMON_TIPO(***pokemon_id***, ***tipo_id***)
  - FK: pokemon_id → POKEMON(id), ON DELETE CASCADE
  - FK: tipo_id → TIPO(id), ON DELETE RESTRICT
- POKEMON_MOVIMIENTO(***pokemon_id***, ***movimiento_id***)
  - FK: pokemon_id → POKEMON(id), ON DELETE CASCADE
  - FK: movimiento_id → MOVIMIENTO(id), ON DELETE RESTRICT

## 4. Diagrama del modelo relacional

```mermaid
erDiagram
    GENERACION ||--o{ POKEMON : "introduce"
    POKEMON |o--o{ POKEMON : "evoluciona en"
    POKEMON ||--o{ POKEMON_TIPO : "tiene"
    TIPO ||--o{ POKEMON_TIPO : "agrupa"
    POKEMON ||--o{ POKEMON_MOVIMIENTO : "conoce"
    MOVIMIENTO ||--o{ POKEMON_MOVIMIENTO : "lo usan"

    USUARIO {
        int id PK
        string username UK
        string nombre
        string password_hash
        string rol "admin o usuario"
        bool activo
    }
    POKEMON {
        int id PK
        string nombre UK
        string imagen_url
        int ataque "valor base"
        int defensa "valor base"
        bool shiny
        int generacion_id FK
        int evoluciona_de_id FK "preevolución (opcional)"
        int nivel_evolucion "opcional"
    }
    GENERACION {
        int id PK
        string nombre UK
    }
    TIPO {
        int id PK
        string nombre UK
    }
    MOVIMIENTO {
        int id PK
        string nombre UK
    }
    POKEMON_TIPO {
        int pokemon_id PK,FK
        int tipo_id PK,FK
    }
    POKEMON_MOVIMIENTO {
        int pokemon_id PK,FK
        int movimiento_id PK,FK
    }
```

## Relaciones

| Relación | Cardinalidad | Cómo se implementa |
|---|---|---|
| Generación → Pokémon | 1:N (una generación, muchos Pokémon; un Pokémon, una generación) | FK `pokemon.generacion_id` |
| Pokémon ↔ Tipo | N:M (un Pokémon, 1 o 2 tipos; un tipo, muchos Pokémon) | Tabla intermedia `pokemon_tipo` con PK compuesta |
| Pokémon ↔ Movimiento | N:M | Tabla intermedia `pokemon_movimiento` con PK compuesta |
| Pokémon → Pokémon (evolución) | 1:N reflexiva (una especie puede evolucionar en varias; cada una evoluciona de una como mucho) | FK `pokemon.evoluciona_de_id` + `nivel_evolucion` |
| Usuario | Sin relación con pokemon en este proyecto | (se relacionará con ejemplar y equipo en el segundo proyecto) |

## Reglas que garantiza la base de datos

- `usuario.username`, `pokemon.nombre` y el `nombre` de cada catálogo son **únicos**.
- `pokemon.generacion_id` es **obligatorio** (NOT NULL).
- Borrar una generación, un tipo o un movimiento en uso **no se permite** (`ON DELETE RESTRICT`). La app avisa con un mensaje. Para que decida siempre la base de datos, en el ORM `Generacion.pokemons` usa `passive_deletes="all"` y `Tipo.pokemons` / `Movimiento.pokemons` son `viewonly=True` (de solo lectura).
- Borrar un Pokémon borra también sus filas en `pokemon_tipo` y `pokemon_movimiento` (CASCADE), y sus evoluciones quedan sin preevolución (SET NULL).
- Lo que valida la aplicación (no se puede con claves): 1 o 2 tipos por Pokémon, al menos 1 movimiento, rangos de ataque y defensa, nivel de evolución entre 1 y 100.
- Se revisará en la fase 10 (casos límite de la API) si `imagen_url` puede quedar vacía.

## Preparado para el segundo proyecto (no se implementa ahora)

```mermaid
erDiagram
    USUARIO ||--o{ EJEMPLAR : "posee"
    POKEMON ||--o{ EJEMPLAR : "es de la especie"
    USUARIO ||--o{ EQUIPO : "forma"
    EQUIPO ||--o{ EQUIPO_EJEMPLAR : "incluye"
    EJEMPLAR ||--o{ EQUIPO_EJEMPLAR : "está en"

    EJEMPLAR {
        int id PK
        int usuario_id FK
        int pokemon_id FK "especie"
        int nivel "nivel actual (1-100)"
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
        int pokemon_id FK "UNIQUE con equipo_id"
    }
```

- El **nivel actual** es del ejemplar, no de la especie. Cuando `ejemplar.nivel` llegue al `nivel_evolucion` de una especie cuya `evoluciona_de_id` sea la del ejemplar, el ejemplar pasa a esa especie (cambia su `pokemon_id`).
- `UNIQUE(equipo_id, pokemon_id)` impide dos Pokémon de la misma especie en un equipo aunque sean ejemplares distintos.

## Por qué la alternativa A

- Las reglas (una sola generación, no borrar catálogos en uso) las garantiza la propia base de datos, no el código.
- Cada catálogo puede tener campos propios más adelante (p. ej. `potencia` en movimiento para las peleas).
- Filtros sencillos y relaciones naturales en SQLAlchemy: `pokemon.generacion` es un objeto y `pokemon.tipos` una lista.
- La alternativa B (catálogo genérico) ahorra tablas pero deja esas reglas en manos del código y es un antipatrón conocido.


## Explicado con nuestras palabras

Para el modelo de datos teníamos dos opciones. Escogimos la A porque preferiamos tener una tabla por catálogo y que todo quede claro, antes que juntar generaciones, tipos y movimientos en una sola tabla y tener que comprobar las reglas desde el código, cosa que era mucho mas laborioso de gestionar a la alrga. Con la A, las reglas las comprueba la propia base de datos: un Pokémon solo puede tener una generación y no se puede borrar un tipo o una generación que estén en uso. Esto aunque se vea algo más complejo queda mucho mas limpio a la larga.

La generación va como una columna (generacion_id) dentro de pokemon, porque cada Pokémon pertenece a una sola generación. Como solo hay un valor por Pokémon, cabe en una columna y no hace falta tabla intermedia.

Los tipos y los movimientos necesitan una tabla intermedia (pokemon_tipo, pokemon_movimiento), porque un Pokémon puede tener varios. Por ejemplo, Gyarados es de tipo Agua y Volador, y una columna solo puede guardar un valor. Cada fila de la tabla intermedia une un Pokémon con un tipo o con un movimiento. Que un Pokémon no tenga más de dos tipos no lo puede comprobar la base de datos, así que lo comprueba la aplicación, cosa que haremos más adelante, pero de momento lo tenemos decidido así.

La evolución se guarda con una columna (evoluciona_de_id) que apunta a la propia tabla pokemon, porque cada Pokémon evoluciona como mucho de otro (Charmeleon evoluciona de Charmander). A su lado guardamos el nivel al que evoluciona (nivel_evolucion), porque es un dato de esa relación y cada Pokémon solo tiene uno. El nivel que va subiendo con los combates no es de la especie, sino de cada Pokémon de cada usuario, y eso irá en la tabla de ejemplares del segundo proyecto.

Además, este modelo permite que cada catálogo tenga campos propios más adelante, con filtros sencillos y relaciones naturales en SQLAlchemy. Descartamos la alternativa B porque, aunque ahorraba tablas, nos obligaba a verificar esas reglas de otra manera y era mucho más complejo.
