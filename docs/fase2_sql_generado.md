# Fase 2 · SQL a mano frente al SQL que genera SQLAlchemy

Entregable de la fase 2: «salida de echo=True comparada con el SQL equivalente».
Salida obtenida con `python -m scripts.probar_orm` (ECHO_SQL=true) el 2026-12-03.
SQLAlchemy usa parámetros (`?`) en lugar de valores pegados en el texto: así no hay inyección SQL.

## Crear tablas

| Lo que escribiríamos a mano | Lo que genera SQLAlchemy (`create_all`) |
|---|---|
| `CREATE TABLE pokemon (id INTEGER PRIMARY KEY, nombre VARCHAR(100) NOT NULL UNIQUE, ..., generacion_id INTEGER NOT NULL REFERENCES generacion(id) ON DELETE RESTRICT, evoluciona_de_id INTEGER REFERENCES pokemon(id) ON DELETE SET NULL, nivel_evolucion INTEGER);` | `CREATE TABLE pokemon (id INTEGER NOT NULL, nombre VARCHAR(100) NOT NULL, imagen_url VARCHAR(255), ... generacion_id INTEGER NOT NULL, evoluciona_de_id INTEGER, nivel_evolucion INTEGER, PRIMARY KEY (id), UNIQUE (nombre), FOREIGN KEY(generacion_id) REFERENCES generacion (id) ON DELETE RESTRICT, FOREIGN KEY(evoluciona_de_id) REFERENCES pokemon (id) ON DELETE SET NULL)` |
| `CREATE TABLE pokemon_tipo (pokemon_id INTEGER REFERENCES pokemon(id) ON DELETE CASCADE, tipo_id INTEGER REFERENCES tipo(id) ON DELETE RESTRICT, PRIMARY KEY (pokemon_id, tipo_id));` | `CREATE TABLE pokemon_tipo (pokemon_id INTEGER NOT NULL, tipo_id INTEGER NOT NULL, PRIMARY KEY (pokemon_id, tipo_id), FOREIGN KEY(pokemon_id) REFERENCES pokemon (id) ON DELETE CASCADE, FOREIGN KEY(tipo_id) REFERENCES tipo (id) ON DELETE RESTRICT)` |

`Mapped[str]` genera `NOT NULL`; `Mapped[str | None]` (imagen_url) admite NULL.

## Insertar

| Python | SQL a mano | SQL generado |
|---|---|---|
| `Pokemon(nombre="Charmeleon", generacion=gen1, evoluciona_de=charmander, nivel_evolucion=16, ...)` | `INSERT INTO pokemon (nombre, ..., generacion_id, evoluciona_de_id, nivel_evolucion) VALUES ('Charmeleon', ..., 1, 1, 16);` | `INSERT INTO pokemon (nombre, imagen_url, ataque, defensa, shiny, generacion_id, evoluciona_de_id, nivel_evolucion) VALUES (?, ?, ?, ?, ?, ?, ?, ?)` con `('Charmeleon', None, 64, 58, 0, 1, 1, 16)` |
| `tipos=[fuego, volador]` (Charizard) | `INSERT INTO pokemon_tipo VALUES (4, 1), (4, 2);` | `INSERT INTO pokemon_tipo (pokemon_id, tipo_id) VALUES (?, ?)` con `[(4, 1), (4, 2)]` |

El ORM ordena los INSERT por dependencias: primero Charmander y Pikachu (no dependen de nadie), después Charmeleon (`evoluciona_de_id=1`) y Charizard (`evoluciona_de_id=3`).

## Navegar por relaciones

| Python | SQL generado |
|---|---|
| `charizard.generacion` (1:N) | `SELECT generacion.id, generacion.nombre FROM generacion WHERE generacion.id = ?` |
| `charizard.tipos` (N:M) | `SELECT tipo.id, tipo.nombre FROM tipo, pokemon_tipo WHERE ? = pokemon_tipo.pokemon_id AND tipo.id = pokemon_tipo.tipo_id` |
| `charmander.evoluciones` (autorrelación) | `SELECT pokemon.* FROM pokemon WHERE ? = pokemon.evoluciona_de_id` |

Cada relación se carga cuando se usa (carga perezosa): por eso aparece un SELECT nuevo cada vez.

## Consultas

| Operación | SQL a mano | SQL generado |
|---|---|---|
| Listar | `SELECT * FROM pokemon ORDER BY nombre;` | `SELECT ... FROM pokemon ORDER BY pokemon.nombre` |
| Buscar | `SELECT * FROM pokemon WHERE lower(nombre) LIKE '%char%';` | `SELECT ... FROM pokemon WHERE lower(pokemon.nombre) LIKE lower(?)` |
| JOIN 1:N | `SELECT p.* FROM pokemon p JOIN generacion g ON g.id = p.generacion_id WHERE g.nombre = 'Generación I';` | `SELECT ... FROM pokemon JOIN generacion ON generacion.id = pokemon.generacion_id WHERE generacion.nombre = ?` |
| JOIN N:M | `SELECT p.* FROM pokemon p JOIN pokemon_tipo pt ON p.id = pt.pokemon_id JOIN tipo t ON t.id = pt.tipo_id WHERE t.nombre = 'Fuego';` | `SELECT ... FROM pokemon JOIN pokemon_tipo AS pokemon_tipo_1 ON pokemon.id = pokemon_tipo_1.pokemon_id JOIN tipo ON tipo.id = pokemon_tipo_1.tipo_id WHERE tipo.nombre = ?` |
| Filtro booleano | `SELECT * FROM pokemon WHERE shiny = 1;` | `SELECT ... FROM pokemon WHERE pokemon.shiny = 1` |
| Orden + paginación | `... ORDER BY p.ataque DESC LIMIT 2 OFFSET 0;` | `... ORDER BY pokemon.ataque DESC LIMIT ? OFFSET ?` con `('Fuego', 2, 0)` |
| Contar | `SELECT count(*) FROM pokemon;` | `SELECT count(*) AS count_1 FROM pokemon` |

## Actualizar y borrar

| Operación | SQL a mano | SQL generado |
|---|---|---|
| Cambiar ataque | `UPDATE pokemon SET ataque = 60 WHERE id = 2;` | `UPDATE pokemon SET ataque=? WHERE pokemon.id = ?` con `(60, 2)` |
| Añadir movimiento (N:M) | `INSERT INTO pokemon_movimiento VALUES (2, 1);` | `INSERT INTO pokemon_movimiento (pokemon_id, movimiento_id) VALUES (?, ?)` con `(2, 1)` |
| Borrar Pikachu | `DELETE FROM pokemon WHERE id = 2;` (el CASCADE borraría sus filas intermedias) | El ORM borra primero `DELETE FROM pokemon_tipo ...` y `DELETE FROM pokemon_movimiento ...`, y después `DELETE FROM pokemon WHERE pokemon.id = ?` |

## Experimentos (trampas del cuaderno)

| Experimento | Qué se ve en el echo | Conclusión |
|---|---|---|
| Borrar el tipo Fuego (en uso) | `DELETE FROM tipo WHERE tipo.id = ?` → `ROLLBACK` → «FOREIGN KEY constraint failed» | ON DELETE RESTRICT funciona porque el PRAGMA foreign_keys=ON está activo |
| Borrar Fuego con su lista de Pokémon **ya cargada** (añadido el 2026-12-03) | Antes de la corrección: el ORM lanzaba `DELETE FROM pokemon_tipo ...` y después `DELETE FROM tipo ...` → **se borraba**. Después: `DELETE FROM tipo ...` → `ROLLBACK` → «FOREIGN KEY constraint failed» | Con la lista cargada, el ORM se saltaba el RESTRICT; se corrige con `viewonly=True` en `Tipo.pokemons` y `Movimiento.pokemons` |
| Olvidar el commit | `INSERT ... 'Bulbasaur'` → `SELECT` lo encuentra → `ROLLBACK`; en una sesión nueva no existe | El flush envía el SQL dentro de la transacción; solo el commit lo hace definitivo |
| Relación con la sesión cerrada | No hay SELECT: error `DetachedInstanceError` (lazy load of attribute 'tipos' cannot proceed) | Las relaciones perezosas se usan mientras la sesión está abierta |
| Borrar una preevolución (Charmander) | `UPDATE pokemon SET evoluciona_de_id=? ...` y `DELETE FROM pokemon ...` | Charmeleon sigue existiendo y queda sin preevolución (SET NULL) |
| `ROLLBACK` al final de cada lectura | `BEGIN (implicit)` ... `ROLLBACK` | Al salir del `with` sin commit se cierra la transacción; en una lectura no deshace nada |
