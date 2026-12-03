# Plan de revisión y preparación de la fase 3

Fecha: 2026-12-03.

Estado del avance: el usuario confirma que todavía hay errores y solicita guardar un commit para continuar corrigiéndolos más adelante. Los errores concretos aún no se han detallado ni diagnosticado. Este punto de guardado no supone el cierre ni la validación funcional de la fase 3.

El proyecto tiene definidos los requisitos y el modelo de datos, y dispone de una implementación del ORM con pruebas por consola. Se ha implementado el esqueleto de la interfaz de Flet de la fase 3: barra lateral y navegación entre Pokémon, Catálogos y Usuarios. El cierre de la fase requiere completar las comprobaciones y la parte de comprensión y autoría del alumno.

Este documento recoge la revisión inicial y el plan de trabajo. Se actualizará a medida que se resuelvan los pendientes y se completen los pasos.

## Alcance y fuentes

- [CONTEXTO.md](./CONTEXTO.md): decisiones, arquitectura prevista y descripción de la siguiente fase.
- [Requisitos](./docs/requisitos.md): funcionalidades previstas para el proyecto completo.
- [Modelo de datos](./docs/modelo_datos.md): entidades, relaciones y reglas.
- [Comparación del SQL](./docs/fase2_sql_generado.md): operaciones del ORM frente al SQL equivalente.
- [Salida guardada de las pruebas](./docs/fase2_salida_probar_orm.txt): evidencia de una ejecución anterior.
- [Bitácora](./BITACORA.md): trabajo registrado y commits asociados.

El ZIP «flet_ia_alumnos.zip» aportado después contiene el enunciado principal y los cuadernos. Se han leído `00_enunciado_del_proyecto.docx`, `cuadernos/cuaderno_fase02_orm_y_sqlite_por_consola.docx` y `cuadernos/cuaderno_fase03_esqueleto_de_la_interfaz.docx` dentro de su carpeta `flet_ia_alumnos/`.

El cuaderno de fase 3 exige una barra lateral NavigationRail, un área de contenido, un main.py mínimo que añada la aplicación principal y una vista por sección, en su propio archivo y como clase que herede de un control. La navegación debe cambiar el contenido de un contenedor. No hace falta un sistema de rutas.

Se mantienen las adaptaciones ya documentadas del equipo: Pokémon, Flet 1.0 y repositorio público autorizado. Las referencias originales a Digimon, Flet 0.86 y repositorio privado no sustituyen esos acuerdos.

La revisión inicial de las fases 1 y 2 fue estática. Durante la implementación de la fase 3 se ha preparado un entorno virtual local, comprobado sus versiones y construido los componentes con Flet. Las pruebas del ORM no se han vuelto a ejecutar: sus pendientes siguen abiertos y no bloquean la navegación vacía.

## Contexto del proyecto

Panel de administración de Pokémon desarrollado con Flet, SQLAlchemy y SQLite. El alcance completo incluye usuarios y roles, gestión de Pokémon y catálogos, búsquedas, filtros, paginación, carga de ejemplos e importación desde PokéAPI. Más adelante se prevé la migración a MariaDB/MySQL.

Cada Pokémon representa una especie. Los ejemplares propios de cada jugador, los equipos y los combates pertenecen a un segundo proyecto.

Versiones verificadas mediante ejecución en el entorno local `.venv`: Python 3.14.6, Flet 1.0.5, SQLAlchemy 2.1.9 y python-dotenv 1.2.4. Las dependencias coinciden con [requirements.txt](./requirements.txt). El Python global tenía Flet 1.1.2; sus paquetes no se han modificado. `.venv` permanece ignorado por Git.

## Estado encontrado

| Parte | Evidencia actual | Pendiente |
|---|---|---|
| Fase 0 | Dependencias fijadas y entorno local preparado. | Ningún cambio adicional para el esqueleto. |
| Fase 1 | Requisitos, alternativas, modelo entidad-relación, modelo relacional y arquitectura documentados. | Resolver la discrepancia sobre el mínimo de movimientos. |
| Fase 2 | Conexión, modelos, relaciones y operaciones por consola implementados; salida de ejecución guardada y comparación SQL documentada. | Revisar los casos de borrado y aclarar el cierre documental. |
| Fase 3 | Alcance contrastado con el cuaderno; componentes y navegación implementados. | Verificación visual, comprobación del alumno y cierre documental/Git. |

### Código disponible

- [main.py](./main.py): configura la ventana y añade AplicacionPrincipal.
- [app/principal.py](./app/principal.py): compone la cabecera, la barra y el contenedor; coordina el cambio de sección.
- [app/components/barra_navegacion.py](./app/components/barra_navegacion.py): componente NavigationRail con tres destinos.
- [app/views/pokemon_view.py](./app/views/pokemon_view.py), [catalogos_view.py](./app/views/catalogos_view.py) y [usuarios_view.py](./app/views/usuarios_view.py): vistas vacías, cada una en su clase y archivo.
- [app/config.py](./app/config.py): carga la configuración del entorno.
- [app/database.py](./app/database.py): configura el motor, las sesiones, las claves foráneas de SQLite y la creación de tablas.
- [app/models.py](./app/models.py): cinco entidades y dos tablas intermedias.
- [scripts/comprobar_conexion.py](./scripts/comprobar_conexion.py): comprueba la conexión y la activación de claves foráneas.
- [scripts/probar_orm.py](./scripts/probar_orm.py): demuestra inserciones, relaciones, consultas, actualizaciones, borrados y errores habituales sobre una base de pruebas separada.

Las entidades son Usuario, Pokémon, Generación, Tipo y Movimiento. Cada Pokémon pertenece a una generación; tipos y movimientos se relacionan con Pokémon mediante tablas intermedias; la preevolución se representa con una referencia a la propia tabla de Pokémon.

Las pantallas y el componente de navegación ya existen. Todavía no existen los repositorios ni servicios. Las operaciones del script de pruebas son demostraciones por consola, no una capa de datos preparada para las vistas.

## Pendientes de la revisión

### 1. Confirmar el cierre de la fase 2

- [ ] Aclarar si se han realizado el cambio manual y las preguntas de comprensión que CONTEXTO.md mantiene como pendientes.
- [ ] Actualizar el estado del proyecto y la bitácora según lo realmente completado.

El historial local ya contiene commits de fase 2. No es necesario rehacerlos ni reescribir el historial para resolver esta discrepancia documental.

### 2. Comprobar el borrado de catálogos en uso

Tipos y movimientos usan `passive_deletes=True`. Hay que comprobar el comportamiento tanto con la colección de Pokémon sin cargar como después de cargarla: en este segundo caso, el ORM puede eliminar las asociaciones antes de borrar el catálogo, evitando que la restricción de la base de datos impida el borrado.

- [ ] Reproducir ambos casos para tipos y movimientos en una base aislada.
- [ ] Verificar que se rechaza el borrado y que se conservan todas las asociaciones.
- [ ] Si se confirma el problema, corregirlo y repetir esos casos.

El experimento actual prueba un tipo en uso con su colección sin cargar. La observación anterior es un riesgo identificado al leer el código; aún no se ha reproducido en este equipo.

### 3. Completar la evidencia de borrado de Pokémon

El script actual borra Pikachu, que no tiene evoluciones asociadas en los datos de prueba. Eso no demuestra el comportamiento al borrar una preevolución.

- [ ] Borrar una especie con evoluciones en una base aislada.
- [ ] Verificar que sus evoluciones siguen existiendo y quedan sin preevolución.
- [ ] Verificar que desaparecen las asociaciones de la especie eliminada con tipos y movimientos.

Para atribuir el resultado a las reglas de la base de datos, distinguir el borrado gestionado por el ORM del borrado mediante SQL directo: el ORM puede eliminar asociaciones o actualizar referencias por su cuenta.

### 4. Acordar el mínimo de movimientos

Los requisitos indican «uno o varios movimientos», mientras que el modelo conceptual permite cero.

- [ ] Decidir si se permite un Pokémon sin movimientos.
- [ ] Alinear requisitos y modelo antes de implementar los formularios y sus validaciones.

### 5. Contrastar el enunciado de la fase 3

- [x] Leer el enunciado principal y los cuadernos de las fases 2 y 3 del ZIP.
- [x] Ajustar este plan a sus componentes, entregables y criterios de evaluación.

El cuaderno permite elegir las secciones. Se mantienen Pokémon, Catálogos y Usuarios, acordes con los requisitos del proyecto. El login llega en la fase 7.

## Plan de la fase 3

Objetivo: disponer de una ventana navegable con secciones vacías y una estructura que permita incorporar después las funcionalidades del proyecto.

### Paso 1. Validar el entorno local

- [x] Comprobar el intérprete y las dependencias frente a las versiones del proyecto.
- [x] Preparar y seleccionar `.venv` con las dependencias fijadas.
- [x] Comprobar sintaxis y construcción de las vistas con Flet 1.0.5.
- [ ] Completar la prueba visual y de cierre de la aplicación de escritorio.

Resultado esperado: un punto de partida reproducible en este equipo.

### Paso 2. Crear la estructura visual principal

- [x] Mantener main.py mínimo: configuración de ventana, creación del componente principal y ft.run.
- [x] Incorporar una cabecera, NavigationRail y una zona central de contenido en AplicacionPrincipal.
- [x] Usar expansión y desplazamiento del contenido; definir tamaño mínimo de escritorio de 640 × 480.

Resultado esperado: la aplicación muestra su estructura general y una sección inicial.

### Paso 3. Incorporar las secciones provisionales

- [x] Añadir las secciones Pokémon, Catálogos y Usuarios.
- [x] Mostrar un título y un mensaje provisional en cada sección.
- [x] Conectar on_change y selected_index con la propiedad content del contenedor y llamar a update().

Resultado esperado: se puede recorrer toda la navegación sin acceso a la base de datos.

### Paso 4. Organizar pantallas y navegación

- [x] Crear una clase por pantalla dentro de [app/views/](./app/views/), heredando de ft.Column.
- [x] Extraer el componente NavigationRail a [app/components/](./app/components/).
- [x] Separar el arranque en main.py de la composición y coordinación en app/principal.py.
- [x] Comprobar que las vistas no importan SQLAlchemy ni hacen consultas.

Los componentes usan `@ft.control` e `init()`, verificados en Flet 1.0.5, sin anotaciones de tipo adicionales. La navegación utiliza on_change, selected_index, Container.content y update(); no introduce rutas ni sintaxis antigua.

### Paso 5. Verificar el comportamiento

- [ ] Abrir la aplicación y comprobar la sección inicial.
- [ ] Recorrer todas las secciones y comprobar que cada opción muestra el contenido correcto.
- [ ] Repetir los cambios de sección y verificar que no se duplican controles.
- [ ] Redimensionar la ventana y comprobar que la navegación sigue siendo accesible.
- [ ] Cerrar la aplicación y revisar que no se han producido errores.

Para este esqueleto visual, la comprobación principal será manual. No hace falta introducir pruebas automáticas que se limiten a repetir su estructura.

Verificación disponible: sintaxis de ocho archivos Python, construcción de los tres componentes de vista, sección inicial Pokémon y conexión del evento al manejador. Se detectó la ventana de escritorio abierta, pero se cerró antes de completar la inspección. El navegador integrado tampoco estuvo disponible. Las casillas de navegación visual, redimensionado y cierre controlado permanecen pendientes; no se presentan como pruebas superadas.

### Paso 6. Documentar y cerrar la fase

- [x] Registrar qué se ha implementado y las comprobaciones disponibles en este plan.
- [x] Actualizar CONTEXTO.md y BITACORA.md con el estado real.
- [ ] El alumno realiza al menos un cambio a mano, lo prueba y lo anota en la bitácora.
- [ ] El alumno responde las dos preguntas de comprensión del cuaderno sin consultar la explicación.
- [ ] Revisar el diff y los archivos incluidos antes del commit.
- [ ] Crear un commit con un mensaje descriptivo de la fase 3 y registrar su identificador.
- [ ] Sincronizar los cambios con el repositorio compartido dentro del flujo de trabajo del equipo.

## Criterios de finalización

La fase 3 se considerará terminada cuando la aplicación arranque en el entorno acordado, permita navegar entre las secciones, marque correctamente la selección, no duplique contenido y mantenga cada vista en su archivo y clase. También requiere un cambio manual del alumno, comprensión de la navegación, documentación y commit. El trabajo generado por la IA no cuenta como cambio manual ni demuestra la comprensión del alumno.

## Cómo ejecutar y entender la navegación

Desde la raíz, en PowerShell, sin necesidad de activar el entorno:

```powershell
.\.venv\Scripts\python.exe main.py
```

Debe aparecer «Panel Pokémon» con Pokémon seleccionado. Catálogos y Usuarios muestran sus propios títulos al pulsarlos. No hace falta configurar una base de datos para esta fase.

El evento `NavigationRail.on_change` entrega el índice seleccionado en `evento.control.selected_index`. AplicacionPrincipal usa ese índice para elegir una de las vistas creadas y asignarla a `area_contenido.content`. Sustituir ese contenido evita acumular pantallas. `area_contenido.update()` envía el cambio al cliente de Flet.

Flet 1.0.5 también tiene actualización automática al terminar los eventos, activada por defecto. Por eso quitar `update()` no demuestra necesariamente un fallo visual. La llamada explícita permite controlar qué parte se actualiza; con la actualización automática desactivada, un cambio requiere un envío explícito para verse.

Referencias oficiales: [NavigationRail](https://flet.dev/docs/controls/navigationrail/) y [componentes reutilizables](https://flet.dev/docs/cookbook/custom-controls/). El comportamiento de actualización automática también se ha contrastado con el paquete local 1.0.5.

Preguntas del cuaderno para el alumno:

1. ¿Qué evento se dispara al cambiar de sección y qué propiedad cambia el contenido?
2. ¿Para qué sirve update() y cómo influye la actualización automática de Flet 1.0?

Cambio manual sugerido: modificar el mensaje provisional de una sección y comprobarlo navegando hasta ella. Registrar qué se ha cambiado realmente; no marcar este punto como completado por adelantado.

## Fuera del alcance de esta fase

- CRUD conectado a la base de datos y formularios completos.
- Login real, hash de contraseñas y aplicación de permisos.
- Búsquedas, filtros y paginación funcionales.
- Carga inicial de datos e importación desde PokéAPI.
- Migración a MariaDB/MySQL.
- Ejemplares, equipos y combates del segundo proyecto.

Estas funcionalidades se incorporarán en sus fases correspondientes. Los pendientes del ORM se conservan para resolverlos antes de conectar los formularios y los borrados a los datos; no es necesario ampliar esa capa para mostrar secciones vacías.
