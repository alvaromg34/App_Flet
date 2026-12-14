# Bitácora de trabajo con IA

Panel de administración de Pokémon · Bruno (noneabouttalk) y Álvaro (alvaromg34) · 2.º ASIR

Registro de cada iteración con la IA: qué pedimos, qué generó, qué hicimos o corregimos nosotros y qué aprendimos.
Cuando algo lo hizo la IA, se dice; cuando lo hizo uno de nosotros, se dice quién.

**Cómo leerla:** primero el [resumen](#resumen); después, una sección por fase con un bloque por iteración;
al final, las [preguntas de los cuadernos](#preguntas-de-los-cuadernos) (para estudiar) y los [pendientes](#pendientes).

---

## Resumen

| Fecha | Iteración | Quién | Resultado | Commit |
|---|---|---|---|---|
| 30/11 | 0.1 Estructura inicial | Bruno | Proyecto, versiones fijadas y Hola mundo | a7ad8cd |
| 30/11 | 0.2 Entorno virtual | Bruno | Python 3.14 + `.venv` con Flet 1.0.5 | a7ad8cd |
| 30/11 | 0.3 Hola mundo | Bruno | App ejecutada y cambio a mano | 4cf67cc |
| 30/11 | 0.4 Git y GitHub | Bruno | Repositorio compartido conectado | 6464d3e, fc1a04c |
| 30/11 | 1.1 Requisitos | Bruno | `docs/requisitos.md` | b5f5846 |
| 30/11 | 1.2 Modelo de datos | Bruno | Alternativa A elegida | c996968 |
| 30/11 | 1.3 Estructura | Bruno | Árbol de carpetas aprobado | 7a1f03d |
| 03/12 | 2.1 Tutor SQL → ORM | Bruno | Conceptos + E/R y relacional textual | 0736f92 |
| 03/12 | 2.2 Conexión | Bruno | `config.py`, `.env`, `database.py` | 0736f92 |
| 03/12 | 2.3 Modelos e inserción | Bruno | `models.py` y `probar_orm.py` | 0736f92 |
| 03/12 | 2.4 Cambio a Pokémon | Bruno | Modelo adaptado de Digimon a Pokémon | 0736f92 |
| 03/12 | 2.5 Consultas | Bruno | Consultas, UPDATE, DELETE y experimentos | 0736f92 |
| 03/12 | 3.1 Esqueleto de la interfaz | Álvaro | Navegación y 3 vistas vacías (con un fallo) | 224b4bc, a2d4a37 |
| 03/12 | 3.2 Revisión de la fase 3 | Bruno | Corregido borrado de catálogos en uso | d30f06b |
| 04/12 | 3.3 Prueba asistida con ventana | Álvaro | Detectado el error de la barra lateral | sin commit |
| 10/12 | 3.4 Prueba con ventana y corrección | Bruno | Barra lateral corregida (`super().init()`) | 89f741b |
| 10/12 | 4.1 Repositorio | Bruno | `pokemon_repo.py` + pruebas | 89f741b |
| 10/12 | 4.2 Listado | Bruno | DataTable + datos iniciales (seed) | 89f741b |
| 10/12 | 4.3 Crear y editar | Bruno | Formulario + 2 fallos corregidos | 234caa7 |
| 10/12 | 4.4 Borrar | Bruno | Borrado con confirmación | 234caa7 |
| 14/12 | 5.1 Catálogos | Bruno | Repositorio + pantalla; nombres únicos sin distinguir mayúsculas ni tildes | 3a9e642 |
| 14/12 | 5.2 Relaciones en el formulario | Bruno | Tipos, movimientos y evolución en el formulario de Pokémon | a2cb2af |
| 14/12 | 5.2b Aspecto visual | Bruno | Estilo Pokédex, compañero animado, diálogos y textos corregidos | a2cb2af |
| 14/12 | 5.3 Inicializar datos | Bruno | Botón «Inicializar datos» y seed idempotente con pruebas | (commit) |

---

## Fase 0 · Preparación

### 0.1 Estructura inicial · 30/11 · Bruno · `a7ad8cd`
- **Qué pedí:** leer el enunciado, la guía y el cuaderno de la fase 0, y preparar el proyecto con Flet 1.0, Python 3.14 y SQLAlchemy 2.x.
- **Qué hizo la IA:** `.gitignore`, `requirements.txt` con versiones fijadas (flet[all] 1.0.5, SQLAlchemy 2.1.9, python-dotenv 1.2.4), `main.py` con un Hola mundo (`ft.run`), `CONTEXTO.md`, `BITACORA.md` y `PROMPT_ARRANQUE.md` adaptados a Flet 1.0.
- **Qué hice yo:** decidí usar Flet 1.0 en lugar de 0.86 y escribir sin anotaciones de tipo (salvo `Mapped` en los modelos).
- **Qué aprendí:** diferencias entre Flet 0.86 y 1.0 (`ft.run`, `ft.Button`, `ft.Colors`). En SQLAlchemy 2.0, las anotaciones `Mapped` definen las columnas y por eso son obligatorias.

### 0.2 Entorno virtual · 30/11 · Bruno · `a7ad8cd`
- **Qué pedí:** cómo crear el entorno si el Mac solo tiene Python 3.9.6.
- **Qué hizo la IA:** los pasos para instalar Python 3.14 junto al del sistema y crear el venv con `python3.14`.
- **Qué hice yo:** instalé Python 3.14.10 con Homebrew. Al copiar un comando con comentario se crearon 6 entornos (`#`, `←`, `no`…): borré los sobrantes y dejé solo `.venv`. Comprobé con `pip show` que dentro están flet 1.0.5 y SQLAlchemy 2.1.9.
- **Qué aprendí:** Flet 1.0 necesita Python 3.10 o superior y el Python del sistema no se toca. En zsh, `#` no es un comentario en la terminal.

### 0.3 Hola mundo · 30/11 · Bruno · `4cf67cc`
- **Qué pedí:** ejecutar el Hola mundo y comprobarlo.
- **Qué hizo la IA:** el comando `flet run main.py` y qué se tenía que ver.
- **Qué hice yo:** cambio a mano en `main.py`: el título de la ventana con nuestros nombres y «Hola mundo» en rojo (`color=ft.Colors.RED`).
- **Qué aprendí:** `flet run` crea la carpeta `.flet/`, que se ignora sola. Si no guardas el archivo (Cmd+S), `git diff` no ve el cambio.

### 0.4 Git y GitHub · 30/11 · Bruno · `6464d3e`, `fc1a04c`
- **Qué pedí:** conectar el proyecto al repositorio compartido `alvaromg34/App_Flet`.
- **Qué hizo la IA:** los comandos del primer commit, el remoto, `pull --allow-unrelated-histories`, el borrado del README y el push.
- **Qué hice yo:** decidimos un repositorio compartido y público (el profesor lo autoriza). El `pull` falló por ramas divergentes: configuré `git config pull.rebase false` y lo repetí.
- **Qué aprendí:** unir dos historiales sin commits comunes, la diferencia entre merge y rebase, y por qué no se fuerza el push en un repositorio compartido.

---

## Fase 1 · Diseño con la IA

### 1.1 Requisitos · 30/11 · Bruno · `b5f5846`
- **Qué pedí:** prompt 1.1, preguntas para definir los requisitos y una lista numerada.
- **Qué hizo la IA:** 5 preguntas, la aclaración especie/ejemplar, opciones para los movimientos y una propuesta de listado. Lista en `docs/requisitos.md`.
- **Qué hice yo:** decidimos que cada fila es una especie, qué catálogos hay, el listado, los filtros, el orden, 10 por página y no borrar catálogos en uso. Quise que cada usuario tuviera su propio ejemplar: patrón especie + ejemplar (la tabla de ejemplares es del segundo proyecto).
- **Qué aprendí:** la diferencia entre modelar especies y ejemplares, y cuándo una relación es N:M.

### 1.2 Modelo de datos · 30/11 · Bruno · `c996968`
- **Qué pedí:** prompt 1.2, dos alternativas de modelo relacional en Mermaid con ventajas y desventajas.
- **Qué hizo la IA:** alternativa A (una tabla por catálogo) y B (catálogo genérico), más la parte de ejemplares y equipos del segundo proyecto (`docs/modelo_alternativas.md`).
- **Qué hice yo:** elegimos la A y confirmamos que un administrador no puede borrarse a sí mismo.
- **Qué aprendí:** por qué una N:M necesita tabla intermedia, `RESTRICT` para no borrar catálogos en uso y `UNIQUE` para no repetir especie en un equipo.

### 1.3 Estructura · 30/11 · Bruno · `7a1f03d`
- **Qué pedí:** prompt 1.3, una estructura de carpetas que separe modelos, repositorios, pantallas y componentes.
- **Qué hizo la IA:** un árbol por capas (`app/database`, `models`, `repositories`, `services`, `views`, `components`, más `scripts`, `data` y `tests`) con el motivo de cada carpeta.
- **Qué hice yo:** aprobamos el árbol y elegimos un solo `catalogo_repo.py` y `models.py` en un archivo. Cambio a mano: el apartado «Explicado con nuestras palabras» de `docs/modelo_datos.md`.
- **Qué aprendí:** la diferencia entre repositorio (lee y guarda) y servicio (decide), y por qué las pantallas no hacen consultas.

---

## Fase 2 · ORM y SQLite por consola

### 2.1 Tutor SQL → ORM · 03/12 · Bruno · `0736f92`
- **Qué pedí:** prompt 2.1, explicar Engine, Session, modelo, relationship y commit comparándolos con SQL (ejemplo alumno/curso).
- **Qué hizo la IA:** una tabla de equivalencias, un ejemplo completo con el SQL de cada línea y 3 preguntas.
- **Qué hice yo:** respondí las preguntas y pedí añadir a `modelo_datos.md` el E/R conceptual y el relacional en notación textual, para revisarlos yo.
- **Qué aprendí:** el engine se crea una vez y hay una session por operación. Sin commit, al cerrar el `with` hay ROLLBACK. Con carga perezosa, `bruno.curso` lanza un segundo SELECT, y por eso salta `DetachedInstanceError` si la sesión está cerrada.

### 2.2 Conexión · 03/12 · Bruno · `0736f92`
- **Qué pedí:** prompt 2.2 (parte), `config`, `.env` y `database.py` con engine, PRAGMA de FK y sesiones.
- **Qué hizo la IA:** `config.py`, `.env`, `.env.example`, `app/database.py` y `scripts/comprobar_conexion.py`.
- **Qué hice yo:** lo ejecuté desde `scripts/` y falló (`No module named 'app'`). Se detectó que un paquete externo llamado «config» tapaba al nuestro: movimos `config.py` a `app/` y el `.env` se carga con ruta explícita.
- **Qué aprendí:** hay que ejecutar siempre desde la raíz con `python -m`. SQLite no aplica las FK si no se activa el PRAGMA en cada conexión. Los nombres de módulos pueden chocar.

### 2.3 Modelos e inserción · 03/12 · Bruno · `0736f92`
- **Qué pedí:** prompt 2.2, los modelos de la sección 5 de CONTEXTO y un script que cree las tablas e inserte datos.
- **Qué hizo la IA:** `app/models.py` y `scripts/probar_orm.py`, con su propia base de datos de prueba; comprobó RESTRICT y CASCADE.
- **Qué hice yo:** ejecuté el script y comparé los `CREATE TABLE` con mi relacional textual.
- **Qué aprendí:** `Table()` para las N:M, la diferencia entre FK y relationship, y `passive_deletes` para que decida la base de datos.

### 2.4 Cambio a Pokémon · 03/12 · Bruno · `0736f92`
- **Qué pedí:** pasar de Digimon a Pokémon adaptando las relaciones (el profesor lo autoriza).
- **Qué hizo la IA:** una propuesta de equivalencias, y adaptó los modelos, el script, los requisitos, el E/R, el relacional y CONTEXTO.
- **Qué hice yo:** decidimos tipo N:M (máximo 2), generación en lugar de nivel y quitar familia. El nivel que sube es del ejemplar; la especie guarda a qué nivel evoluciona. Adapté con mis palabras el apartado de `modelo_datos.md`, partiendo de un ejemplo de la IA.
- **Qué aprendí:** autorrelación (FK a la misma tabla, `remote_side`). El ORM ordena los INSERT por dependencias, así que no hay que suponer los id.

### 2.5 Consultas · 03/12 · Bruno · `0736f92`
- **Qué pedí:** prompt 2.3, listar, buscar, filtrar con JOIN, actualizar y borrar, comparando con el SQL a mano.
- **Qué hizo la IA:** las secciones 4 a 7 de `probar_orm.py`: consultas, UPDATE, DELETE y experimentos (RESTRICT, commit olvidado, `DetachedInstanceError`). Comparación guardada en `docs/fase2_sql_generado.md`.
- **Qué hice yo:** comparé cada «SQL a mano» con el echo.
- **Qué aprendí:** `ilike` genera `lower(...) LIKE lower(?)`. Un JOIN N:M pasa por la tabla intermedia. LIMIT/OFFSET sirven para paginar. Flush no es commit: Bulbasaur se ve dentro de la sesión pero no se guarda.

---

## Fase 3 · Esqueleto de la interfaz

### 3.1 Esqueleto de la interfaz · 03/12 · Álvaro · `224b4bc`, `a2d4a37`
- **Qué pedí:** aporté el ZIP del cuaderno y pedí adaptar el esqueleto a tres secciones (Pokémon, Catálogos y Usuarios). Después avisé de que había errores y pedí guardar el avance.
- **Qué hizo la IA:** creó `AplicacionPrincipal`, la `NavigationRail` y tres vistas vacías, simplificó `main.py` y preparó el `.venv`. Guardó el commit del avance.
- **Qué hice yo:** pedí ayuda para construir el esqueleto y conservar el avance, pero no aporté el mensaje del error en ese momento. Mi cambio a mano y mi explicación sin consultar están pendientes (ver [pendientes](#pendientes)).
- **Qué aprendí:** guardar un commit no valida la interfaz. Tengo que poder explicar yo la navegación y la actualización de la pantalla.

### 3.2 Revisión de la fase 3 · 03/12 · Bruno · `d30f06b`
- **Qué pedí:** revisar la fase 3 de Álvaro contra el cuaderno.
- **Qué hizo la IA:** revisó ejecutando el código (la navegación funcionaba en pruebas sin ventana) y reprodujo un fallo de la fase 2 que había detectado la IA de Álvaro: con la lista cargada se podía borrar un tipo o movimiento en uso.
- **Qué hice yo:** decidí aplicar `viewonly=True` en `Tipo.pokemons` y `Movimiento.pokemons` (probado con los experimentos a2 y d), exigir al menos 1 movimiento por Pokémon y eliminar `PLAN.md`.
- **Qué aprendí:** un RESTRICT probado en un solo caso no está comprobado. `viewonly` hace que el ORM no toque la tabla intermedia desde el catálogo.

### 3.3 Prueba asistida con ventana · 04/12 · Álvaro · sin commit
- **Qué pedí:** compartí la revisión de Bruno y pedí actualizar Git, probar la app con ventana y completar la documentación. También pedí cambiar el texto de la vista Pokémon y ayuda con el prompt 3.1 y las preguntas.
- **Qué hizo la IA:** `git pull --ff-only`, fijó `user.name` a `alvaromg34`, abrió `main.py` con el `.venv` (Windows) y vio que la barra lateral mostraba «Error displaying NavigationRail: height is unbounded» (también maximizando). Cambió el texto de `PokemonView` (cambio no subido; la vista se rehízo en la fase 4) y redactó un borrador del prompt 3.1 y de las respuestas.
- **Qué hice yo:** solicité estas comprobaciones y cambios a la IA; no los presento como una prueba ni un cambio hechos por mí.
- **Qué aprendí:** un error de dibujo no se ve instanciando los controles sin ventana. Un error visible en la ventana no tiene por qué producir un traceback de Python.

### 3.4 Prueba con ventana y corrección · 10/12 · Bruno · `89f741b`
- **Qué pedí:** ejecuté la app, la barra lateral no aparecía («NavigationRail: height is unbounded») y pedí encontrar la causa.
- **Qué hizo la IA:** el diagnóstico: los `init()` de los componentes no llamaban a `super().init()`, así que `Column`/`Row` perdían la marca interna `host_expanded`, `expand` no funcionaba y la barra recibía una altura infinita. Añadió `super().init()` en los 5 componentes.
- **Qué hice yo:** probé con ventana, vi el error y confirmé que, tras la corrección, la barra aparece y navega entre las 3 secciones. Cambio a mano: el subtítulo de `principal.py` («Administración de Pokémons»).
- **Qué aprendí:** un componente que hereda de un control de Flet debe llamar a `super().init()`.

**Borrador del prompt 3.1 (redactado por la IA de Álvaro, pendiente de contrastar con el cuaderno):**
> Estoy desarrollando con Bruno un panel de administración de Pokémon en Python 3.14 y Flet 1.0.5. Crea el esqueleto de la interfaz con tres secciones: Pokémon, Catálogos y Usuarios. Usa NavigationRail con on_change y selected_index para seleccionar la vista y un Container cuya propiedad content se sustituya al navegar, sin acumular pantallas. Separa PokemonView, CatalogosView y UsuariosView en app/views, BarraNavegacion en app/components y la composición en app/principal.py. Deja main.py para configurar la ventana y arrancar con ft.run(main). Usa clases con @ft.control e init(), nombres en español y ninguna consulta a SQLAlchemy desde las vistas. No implementes todavía CRUD ni login.

---

## Fase 4 · CRUD de Pokémon

> Por falta de tiempo pedimos el código paso a paso sin usar antes las plantillas del cuaderno. Los prompts que aparecen son esas plantillas **rellenadas después, con ayuda de la IA**.

### 4.1 Repositorio · 10/12 · Bruno · `89f741b`
- **Qué pedí:** seguir con la fase 4 con las decisiones recomendadas. Prompt 4.1 (rellenado después):
  > Crea app/repositories/pokemon_repo.py con funciones para listar, obtener, crear, actualizar y borrar Pokémon usando SQLAlchemy 2.1.9 en estilo 2.0 (select(), Mapped, mapped_column) y una sesión por operación (with SessionLocal() as session), devolviendo los objetos con sus relaciones ya cargadas. Restricción de capas: las vistas no importan SQLAlchemy ni los modelos, solo el repositorio. Incluye manejo de errores (nombre repetido e IntegrityError traducidos a una excepción ErrorDatos con un mensaje para el usuario) y docstrings en español. Dime cómo probarlo con un script de consola sobre una base de datos de prueba.
- **Qué hizo la IA:** `app/repositories/pokemon_repo.py` (listar, obtener, crear, actualizar y borrar), `errores.py` (`ErrorDatos`) y `scripts/probar_repo.py` con 8 comprobaciones, incluidos los casos de error.
- **Qué hice yo:** acepté las decisiones: Dropdown de generación con datos iniciales, objetos con relaciones precargadas, validación en la vista y errores de base de datos en el repositorio.
- **Qué aprendí:** el patrón repositorio. `selectinload` evita una consulta por fila.

### 4.2 Listado · 10/12 · Bruno · `89f741b`
- **Qué pedí:** prompt 4.2 (rellenado después):
  > Crea la vista de Pokémon con un ft.DataTable de Flet 1.0 que use solo pokemon_repo. Columnas: imagen, nombre, generación, tipos, ataque, defensa y shiny. Estructura actual del proyecto: sección 4 de CONTEXTO.md, app/principal.py y app/views/pokemon_view.py. Dime qué comprobación debo hacer y qué debería ver (la tabla con los Pokémon cargados con un seed que no duplique datos).
- **Qué hizo la IA:** `PokemonView` con DataTable que usa solo `pokemon_repo.listar()`, `seed_service.py` con `scripts/seed.py` (idempotente) y `main.py` creando las tablas al arrancar.
- **Qué hice yo:** ejecuté el seed dos veces (sin duplicar) y comprobé la tabla con los 7 Pokémon en la ventana.
- **Qué aprendí:** idempotente significa que se puede ejecutar varias veces con el mismo resultado; aquí se consigue buscando por nombre antes de crear.

### 4.3 Crear y editar · 10/12 · Bruno · `234caa7`
- **Qué pedí:** prompt 4.3 (rellenado después):
  > Añade un formulario de alta y edición de Pokémon en un ft.AlertDialog que se muestre con page.show_dialog (Flet 1.0, no page.open) con validación de nombre (obligatorio), ataque y defensa (enteros entre 1 y 255), generación (obligatoria) e imagen (URL opcional), mostrando el error debajo de cada campo con la propiedad error (error_text en el Dropdown) y los errores de base de datos dentro del diálogo. Reutiliza el mismo formulario para crear y para editar.
- **Qué hizo la IA:** `FormularioPokemon` para alta y edición, validación por campo, `ErrorDatos` dentro del diálogo, SnackBar de éxito y `catalogo_repo.listar` para el Dropdown. Corrigió los dos fallos que encontré yo: ruta absoluta de SQLite en `config.py` y `self.update()` tras guardar.
- **Qué hice yo:** encontré dos fallos probando. El Dropdown de generación salía vacío (`flet run` usaba otra `pokemon.db`) y la tabla no se refrescaba al crear (había que cambiar de sección). Comprobé el alta (Raichu), la edición y el nombre repetido.
- **Qué aprendí:** `flet run` cambia la carpeta de trabajo y las rutas relativas fallan. La actualización automática de Flet 1.0 no actúa si en el evento ya se llamó a `update()`.

### 4.4 Borrar · 10/12 · Bruno · `234caa7`
- **Qué pedí:** prompt 4.4 (rellenado después):
  > Añade el borrado de Pokémon con un diálogo de confirmación modal (Cancelar o Borrar) y un SnackBar con el resultado al terminar. Después la tabla debe recargarse desde el repositorio y actualizarse al momento. Pídele que te explique el flujo completo desde que se pulsa la papelera hasta que se borra en la base de datos.
- **Qué hizo la IA:** `components/dialogo_confirmar.py` (`confirmar()`, modal y reutilizable), el botón de borrar por fila, el SnackBar con el resultado y columnas más juntas.
- **Qué hice yo:** cambio a mano en los textos del borrado («Borrar Pokémon Definitivamente» y «El Pokémon … ha sido borrado.»). Borré a Raichu con la ventana y comprobé la confirmación, mi texto, la tabla actualizada y el aviso.
- **Qué aprendí:** borrar siempre con confirmación. Al borrar un Pokémon, sus evoluciones quedan sin preevolución (SET NULL).

---

## Fase 5 · Catálogos, relaciones y datos iniciales (rama `fase-5-catalogos`)

### 5.1 Catálogos · 14/12 · Bruno · 3a9e642
- **Qué pedí:** el CRUD de los catálogos. Prompt 5.1:

> Añade Create, Read, Update y Delete del catálogo Pokémon siguiendo lo que ya tenemos en la vista de Pokémon. Dámelo en un .py.
- **Qué hizo la IA:** `catalogo_repo.py` con crear, actualizar, borrar (no deja borrar lo que está en uso y dice cuántos Pokémon lo usan), `contar_usos` y `listar_con_usos` (una sola consulta con LEFT JOIN + GROUP BY). `catalogos_view.py` con tres tablas (generaciones, tipos y movimientos), cada una con botón «+», editar y borrar con confirmación. `scripts/probar_catalogos.py` con las pruebas.
- **Fallo que encontré yo probando:** me dejaba crear «psiquico» aunque ya existía «Psíquico», porque el `UNIQUE` de la base de datos compara el texto exacto. La IA añadió `app/repositories/texto.py` con `normalizar()` (ignora mayúsculas, tildes y espacios dobles) y la usan los repositorios de catálogos y de Pokémon. Los dos «Acero» no eran un fallo: uno era un tipo y otro lo creé sin querer en Generaciones, y en catálogos distintos sí se puede repetir el nombre.
- **Qué hice yo:** ejecuté `python -m scripts.probar_catalogos` y salió todo OK. Probé todo en la ventana y funcionaba bien, pero al crear dos tipos iguales cambiando una mayúscula se duplicaban, y tuvimos que corregirlo. Después del arreglo probé que ya no se duplicaban y funcionaba correctamente.
- **Cambio a mano (fase 5):** en `usuarios_view.py` cambié el texto «Próximamente» por «Pokeparada Siguiente...» (entró en el commit a2cb2af).
- **Qué aprendí:** contar los usos de todos los elementos en una consulta (GROUP BY) en vez de una por fila; reutilizar una clase (SeccionCatalogo) para tres catálogos; un `UNIQUE` no evita nombres «casi iguales».

### 5.2 Relaciones en el formulario · 14/12 · Bruno · a2cb2af
- **Qué pedí:** prompt 5.2, con los huecos rellenados por mí y corregidos con la IA (yo había puesto `on_change` y era `on_select`):

> En **pokemon_form.py** añade **casillas (Checkbox) para elegir 1 o 2 tipos y al menos 1 movimiento, un Dropdown «evoluciona de» y un campo con el nivel de evolución**, cargados desde **los repositorios (catalogo_repo y pokemon_repo), sin que la vista toque la base de datos** (recuerda **que en Flet 1.0 el Dropdown usa on_select, no on_change**). Explícame **cómo se guarda la relación N:M en las tablas intermedias pokemon_tipo y pokemon_movimiento** y **cómo evitar consultas repetidas al mostrar los tipos en la tabla**.

- **Qué hizo la IA:** en `pokemon_repo.py`, `crear` y `actualizar` reciben `tipos_ids`, `movimientos_ids`, `evoluciona_de_id` y `nivel_evolucion`, y comprueban las reglas: 1–2 tipos, al menos 1 movimiento, no evolucionar de sí mismo, sin ciclos, y nivel 1–100 solo si hay preevolución. En `pokemon_form.py`, casillas para tipos y movimientos y un Dropdown de evolución con `on_select`, que activa el campo de nivel. Amplió `scripts/probar_repo.py` con las reglas nuevas.
- **Cómo se guarda la relación:** al asignar `pokemon.tipos = [lista de Tipo]`, SQLAlchemy escribe en `pokemon_tipo` una fila (pokemon_id, tipo_id) por cada tipo, y borra las que sobran al editar. La evolución es una FK a la misma tabla (`evoluciona_de_id`).
- **Cómo se evitan consultas repetidas:** `selectinload` en el repositorio carga los tipos de TODOS los Pokémon en una sola consulta extra (`... WHERE pokemon_id IN (...)`), no una por fila.
- **Qué hice yo:** `probar_repo` todo OK. En el formulario probé los movimientos, los tipos y «evoluciona de»: comprobé que aparecen y que funcionan. Si creo uno sin tipos da error, y si tiene más de 255 de defensa también.
- **Qué aprendí:** las reglas del Pokémon (1 o 2 tipos, al menos un movimiento, nivel de 1 a 100, sin ciclos de evolución) se comprueban y se configuran en `pokemon_repo`, no en la pantalla. Los datos se guardan en la base de datos; los tipos y movimientos, en las tablas intermedias `pokemon_tipo` y `pokemon_movimiento`.

### 5.2b Aspecto visual · 14/12 · Bruno · a2cb2af
- **Qué pedí:** que el programa se viera más bonito. Tras ver la primera versión (tarjetas redondeadas), pedí que fuera más rústico, no tan circular y con los menús más tipo Pokémon, como una Pokédex antigua, y un pequeño Pokémon que fuera andando y escalando por la app, como un compañero. Después pedí poder elegir el compañero entre mis Pokémon y que se corrigieran los textos de la app.
- **Qué hizo la IA:**
  - `app/components/estilo.py`: estilo «Pokédex antigua». Esquinas casi rectas, bordes gruesos oscuros, sombras sin difuminar, fuente pixelada (Press Start 2P, de Google Fonts) para los títulos, y tipos con su color oficial. `aplicar_tema(page)` pone botones, diálogos y casillas cuadrados en toda la app.
  - Cabecera roja con la lente azul y las tres luces de la Pokédex. Menú lateral sobre el cuerpo rojo, con la sección elegida como una tecla crema. Las secciones se ven dentro de una «pantalla» crema con marco.
  - En Catálogos, cada catálogo va en su panel, con el título y el «+» siempre visibles.
  - `app/components/companero.py`: un Pikachu animado (sprite de PokeAPI) en `page.overlay`. Camina por abajo, trepa por el borde derecho, baja y vuelve; al hacerle clic saluda. Se mueve con `animate_position` y `animate_rotation`, y un bucle asíncrono (`page.run_task`). En la cabecera hay un desplegable «Compañero» (con `on_select`) para elegir cualquiera de los Pokémon con imagen. El sprite animado se obtiene del número de Pokédex de su imagen (solo existe hasta la generación V; si no hay, se usa la imagen normal).
  - Selector del compañero más vistoso (también lo pedí yo): un recuadro crema con marco y sombra, con la miniatura animada del compañero actual, la etiqueta «COMPAÑERO» pixelada y un desplegable sin borde donde cada Pokémon sale con su miniatura.
  - Diálogos con el mismo estilo (también lo pedí yo, porque se veían básicos): barra roja con el título pixelado, fondo crema, campos con borde oscuro que se pone rojo al escribir, y botones con borde. Están en `dialogo()`, `estilo_campo()`, `boton_principal()` y `boton_secundario()` de `estilo.py`, y los usan el formulario de Pokémon, el de catálogos y la confirmación de borrado.
  - Corrección de textos: «Pokémons» → «Pokémon» (el plural es invariable, y en español las palabras acabadas en -n no hacen el plural con -s); «Nuevo generación» → «Nueva generación» (concordancia de género); «Definitivamente» sin mayúscula; «nv.» → «nivel»; mensajes de catálogos como «Se ha creado «X».», que vale para masculino y femenino; números pequeños en letra («uno o dos tipos»).
- **Qué hice yo:** abrí la app y lo vi bien.
- **Qué aprendí:** juntar el estilo en un solo módulo y en el tema de la página para cambiar el aspecto de todas las pantallas desde un sitio.

### 5.3 Inicializar datos · 14/12 · Bruno · (commit)
- **Qué pedí:** prompt 5.3, rellenado contestando preguntas de la IA. Acerté el botón (en Catálogos) y qué debía cargar (generaciones, tipos, movimientos y Pokémon). Me equivoqué con el script: dije `probar_catalogos`, que es de pruebas, y el bueno es `seed.py`. No sabía la propiedad (idempotente) ni qué pasaría sin ella, y me lo explicó la IA.

> Crea **el script scripts/seed.py (que llama a inicializar_datos() de seed_service)** y **un botón «Inicializar datos» en la pantalla de Catálogos** que **cargue generaciones, tipos, movimientos y Pokémon de ejemplo**. Debe poder **ejecutarse varias veces sin duplicar datos (idempotente)**. Explícame **qué ocurriría si no fuera idempotente y lo pulsara varias veces**.

- **Qué hizo la IA:**
  - Botón «Inicializar datos» en la cabecera de Catálogos. Llama a `seed_service.inicializar_datos()` (la vista no toca la base de datos), recarga las tablas y dice lo que ha añadido («Se han añadido 9 generaciones, 18 tipos, 12 movimientos y 7 Pokémon.») o que ya estaba todo cargado.
  - Fallo encontrado al revisar el seed: buscaba por el nombre exacto, así que si alguien renombraba «Fuego» a «fuego», al pulsar el botón se creaba otro «Fuego» (en SQLite el `UNIQUE` distingue mayúsculas). Ahora usa la misma `normalizar()` que los repositorios. Además, toda la carga va en una sola transacción: si algo falla, no se guarda nada y sale un aviso.
  - `scripts/probar_seed.py` con 8 comprobaciones: la 1.ª vez crea todo, la 2.ª no crea nada, 3 veces más sin duplicar, relaciones correctas, renombrar «Fuego» no duplica, y borrar a Squirtle hace que se cree solo él.
  - El aviso de la tabla de Pokémon vacía ahora dice que se pulse «Inicializar datos» (antes mandaba ejecutar un comando).
- **Qué ocurriría si no fuera idempotente:** cada pulsación volvería a meter los datos. En una tabla sin restricciones habría 7, 14, 21… Pokémon repetidos. En nuestra base de datos los nombres son `UNIQUE`, así que en vez de duplicar daría un error (IntegrityError) y no se guardaría nada.
- **Qué hice yo:** pulsé «Inicializar datos» y salió «Los datos de ejemplo ya estaban cargados: no se ha añadido nada.» (ya tenía los datos de antes), así que no se cambió nada.
- **Qué aprendí:** la idempotencia es esencial para que repetir una operación (pulsar dos veces, volver a ejecutar un script) no cause problemas de duplicados ni errores: el resultado es el mismo la hagas una vez o muchas.

---

## Preguntas de los cuadernos

Respuestas corregidas, para estudiar. Las de las fases 0 a 4 las respondió Bruno y se corrigieron con la IA. Álvaro tiene pendiente responder sin consultar las de la fase 3.

**Fase 0**
- *¿Qué versión de Flet tengo y cuál declaro a la IA?* Flet 1.0.5, y a la IA le digo «Flet 1.0 (1.0.5)». Tienen que coincidir porque la IA escribe código para la versión que le dices.
- *¿Por qué fijo las versiones en requirements.txt?* Para que el entorno sea reproducible: todos instalamos exactamente las mismas versiones de todos los paquetes.

**Fase 1**
- *¿Por qué la alternativa A?* La base de datos garantiza las reglas (una sola generación, no borrar catálogos en uso) y cada catálogo puede tener campos propios. La B es el antipatrón «una tabla para todo».
- *¿Qué cardinalidad tiene cada relación?* Generación–Pokémon 1:N (FK en `pokemon`). Pokémon–Tipo y Pokémon–Movimiento N:M (tabla intermedia, porque una columna solo guarda un valor). Evolución: 1:N reflexiva.
- *¿Por qué las pantallas no hacen consultas?* Para cambiar de base de datos sin tocar la interfaz, reutilizar las consultas y probarlas sin ventana.

**Fase 2**
- *¿Engine frente a session?* El engine es la conexión (dónde está la base de datos) y se crea una vez. La session es una transacción y se abre una por operación.
- *¿Qué pasa si olvido el commit?* Al cerrar la sesión hay ROLLBACK y no se guarda nada. El flush envía el SQL dentro de la transacción; el commit lo hace definitivo.
- *¿Qué SQL genera cada operación?* Ver `docs/fase2_sql_generado.md`.

**Fase 3**
- *¿Qué evento se dispara al cambiar de sección y qué propiedad cambia el contenido?* `on_change` de la NavigationRail. Se cambia `area_contenido.content` según `selected_index`.
- *¿Por qué hace falta update()?* Envía a la ventana los cambios. Flet 1.0 lo hace solo al terminar el evento, salvo que ya se haya llamado a `update()` en ese evento. Sirve también para mostrar algo antes de que termine (por ejemplo, «Importando…»).

**Fase 4**
- *¿Por qué la pantalla no usa select()?* Las consultas solo están en el repositorio (separación en capas). «Vista» aquí es la pantalla de Flet, no un `CREATE VIEW` de SQL.
- *¿Cómo se refresca la tabla tras crear, editar o borrar?* `recargar()` vuelve a pedir los datos al repositorio y `self.update()` los envía. Es imprescindible porque `show_dialog`/`pop_dialog` ya llamaron a `update()` y no hay actualización automática.
- *¿Qué pasa si dos Pokémon tienen el mismo nombre?* El repositorio lo comprueba antes de guardar y lanza `ErrorDatos`. El formulario lo muestra en rojo sin cerrarse. La base de datos tiene `UNIQUE` como red de seguridad.
- *¿Error de validación o error de base de datos?* El de validación lo detecta la pantalla antes de guardar (campo vacío, número fuera de rango). El de base de datos lo detecta el repositorio al guardar (nombre repetido, FK inexistente).

**Fase 5** (no las sabía: me las explicó la IA el 14/12; pendiente responderlas yo sin mirar)
- *¿Qué ocurre si borro una generación que tiene Pokémon?* No se deja: sale «No se puede borrar «Generación I»: 7 Pokémon lo usan.». Hay dos barreras: el repositorio cuenta los usos antes de borrar (para dar un mensaje claro) y la base de datos tiene la FK con `ON DELETE RESTRICT` (con `PRAGMA foreign_keys=ON` en SQLite). CASCADE borraría los Pokémon (peligroso) y SET NULL no vale porque la generación es obligatoria. Con tipos y movimientos en uso pasa lo mismo.
- *¿Cómo se guarda y cómo se muestra la relación?* Pokémon–tipo es N:M, así que va en la tabla intermedia `pokemon_tipo` (pokemon_id, tipo_id), con una fila por cada tipo. Se guarda en el repositorio con `pokemon.tipos = [...]`, y SQLAlchemy inserta o borra las filas. Se muestra cargando los tipos con `selectinload`, que hace una sola consulta para todos los Pokémon y no una por fila; la vista solo lee `pokemon.tipos`. La generación es 1:N (FK `generacion_id` en `pokemon`).
- *¿Cómo consigue el script no duplicar datos?* Es idempotente: antes de crear cada registro lo busca por su nombre (con `normalizar()`) y solo crea lo que falta. Todo va en una sola transacción y, como última barrera, los nombres son `UNIQUE`.

---

## Pendientes

- **Álvaro, fase 3:** hacer y describir un cambio a mano propio, responder sin consultar las dos preguntas de la fase 3 y contrastar el borrador del prompt 3.1 con el cuaderno (`flet_ia_alumnos/cuadernos/cuaderno_fase03_esqueleto_de_la_interfaz.docx`).
