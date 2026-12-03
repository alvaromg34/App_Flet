# Plan de revisión y preparación de la fase 3

Fecha: 2026-12-03.

El proyecto tiene definidos los requisitos y el modelo de datos, y dispone de una implementación del ORM con pruebas por consola. El siguiente objetivo es construir el esqueleto de la interfaz de Flet y permitir la navegación entre secciones vacías.

Este documento recoge la revisión inicial y el plan de trabajo. Se actualizará a medida que se resuelvan los pendientes y se completen los pasos.

## Alcance y fuentes

- [CONTEXTO.md](./CONTEXTO.md): decisiones, arquitectura prevista y descripción de la siguiente fase.
- [Requisitos](./docs/requisitos.md): funcionalidades previstas para el proyecto completo.
- [Modelo de datos](./docs/modelo_datos.md): entidades, relaciones y reglas.
- [Comparación del SQL](./docs/fase2_sql_generado.md): operaciones del ORM frente al SQL equivalente.
- [Salida guardada de las pruebas](./docs/fase2_salida_probar_orm.txt): evidencia de una ejecución anterior.
- [Bitácora](./BITACORA.md): trabajo registrado y commits asociados.

El Word aportado, «Anexo C · Git y GitHub con Visual Studio Code», es una guía de Git, no el enunciado completo. El alcance propuesto para la fase 3 procede de CONTEXTO.md y queda pendiente de contrastarlo con el enunciado principal o el cuaderno de esa fase.

La revisión inicial ha sido estática: se ha leído el código, la documentación, el historial local y la salida guardada. No se han ejecutado la aplicación ni las pruebas en este equipo durante esta revisión. Por tanto, la evidencia anterior no equivale a una validación del entorno local actual.

## Contexto del proyecto

Panel de administración de Pokémon desarrollado con Flet, SQLAlchemy y SQLite. El alcance completo incluye usuarios y roles, gestión de Pokémon y catálogos, búsquedas, filtros, paginación, carga de ejemplos e importación desde PokéAPI. Más adelante se prevé la migración a MariaDB/MySQL.

Cada Pokémon representa una especie. Los ejemplares propios de cada jugador, los equipos y los combates pertenecen a un segundo proyecto.

Versiones fijadas en [requirements.txt](./requirements.txt): Flet 1.0.5, SQLAlchemy 2.1.9 y python-dotenv 1.2.4. CONTEXTO.md indica Python 3.14. Estas versiones deben comprobarse en el entorno de este equipo antes de ejecutar o implementar la interfaz.

## Estado encontrado

| Parte | Evidencia actual | Pendiente |
|---|---|---|
| Fase 0 | Dependencias fijadas, configuración de Git y ventana de Flet con «Hola mundo». | Comprobar el arranque en este equipo. |
| Fase 1 | Requisitos, alternativas, modelo entidad-relación, modelo relacional y arquitectura documentados. | Resolver la discrepancia sobre el mínimo de movimientos. |
| Fase 2 | Conexión, modelos, relaciones y operaciones por consola implementados; salida de ejecución guardada y comparación SQL documentada. | Revisar los casos de borrado y aclarar el cierre documental. |
| Fase 3 | CONTEXTO.md define el objetivo como navegación entre secciones vacías. | Implementación pendiente y alcance por contrastar con el enunciado completo. |

### Código disponible

- [main.py](./main.py): muestra únicamente el «Hola mundo» de Flet.
- [app/config.py](./app/config.py): carga la configuración del entorno.
- [app/database.py](./app/database.py): configura el motor, las sesiones, las claves foráneas de SQLite y la creación de tablas.
- [app/models.py](./app/models.py): cinco entidades y dos tablas intermedias.
- [scripts/comprobar_conexion.py](./scripts/comprobar_conexion.py): comprueba la conexión y la activación de claves foráneas.
- [scripts/probar_orm.py](./scripts/probar_orm.py): demuestra inserciones, relaciones, consultas, actualizaciones, borrados y errores habituales sobre una base de pruebas separada.

Las entidades son Usuario, Pokémon, Generación, Tipo y Movimiento. Cada Pokémon pertenece a una generación; tipos y movimientos se relacionan con Pokémon mediante tablas intermedias; la preevolución se representa con una referencia a la propia tabla de Pokémon.

Todavía no existen las capas de repositorios, servicios y pantallas previstas en la arquitectura. Las operaciones del script de pruebas son demostraciones por consola, no una capa de datos preparada para las vistas.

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

### 5. Obtener el enunciado de la fase 3

- [ ] Leer el enunciado principal o el cuaderno de la fase 3 cuando esté disponible.
- [ ] Ajustar este plan a sus pantallas, entregables y criterios de evaluación.

## Plan propuesto para la fase 3

Objetivo: disponer de una ventana navegable con secciones vacías y una estructura que permita incorporar después las funcionalidades del proyecto.

### Paso 1. Validar el entorno local

- [ ] Comprobar el intérprete seleccionado y las dependencias frente a las versiones del proyecto.
- [ ] Preparar el entorno local si falta.
- [ ] Ejecutar el «Hola mundo» actual y comprobar que la ventana abre y cierra correctamente.

Resultado esperado: un punto de partida reproducible en este equipo.

### Paso 2. Crear la estructura visual principal

- [ ] Adaptar main.py para configurar la ventana principal.
- [ ] Incorporar una cabecera, una navegación visible y una zona central de contenido.
- [ ] Mantener una distribución legible al redimensionar la ventana.

Resultado esperado: la aplicación muestra su estructura general y una sección inicial.

### Paso 3. Incorporar las secciones provisionales

- [ ] Añadir las secciones Pokémon, Catálogos y Usuarios, sujetas a confirmación por el enunciado.
- [ ] Mostrar un título y un mensaje provisional en cada sección.
- [ ] Cambiar el contenido al seleccionar una opción y señalar la sección activa.

Resultado esperado: se puede recorrer toda la navegación sin acceso a la base de datos.

### Paso 4. Organizar pantallas y navegación

- [ ] Crear una clase por pantalla dentro de la carpeta prevista `app/views/`.
- [ ] Extraer el componente de navegación a la carpeta prevista `app/components/`.
- [ ] Mantener el arranque y la coordinación en main.py.
- [ ] Comprobar que las vistas no importan SQLAlchemy ni hacen consultas.

Las carpetas y archivos se crearán cuando se necesiten, siguiendo la arquitectura acordada. Se verificarán las APIs utilizadas contra la versión de Flet del proyecto antes de escribir el código.

### Paso 5. Verificar el comportamiento

- [ ] Abrir la aplicación y comprobar la sección inicial.
- [ ] Recorrer todas las secciones y comprobar que cada opción muestra el contenido correcto.
- [ ] Repetir los cambios de sección y verificar que no se duplican controles.
- [ ] Redimensionar la ventana y comprobar que la navegación sigue siendo accesible.
- [ ] Cerrar la aplicación y revisar que no se han producido errores.

Para este esqueleto visual, la comprobación principal será manual. No hace falta introducir pruebas automáticas que se limiten a repetir su estructura.

### Paso 6. Documentar y cerrar la fase

- [ ] Registrar qué se ha implementado y cómo se ha comprobado.
- [ ] Actualizar CONTEXTO.md y BITACORA.md con el estado real.
- [ ] Revisar el diff y los archivos incluidos antes del commit.
- [ ] Crear un commit con un mensaje descriptivo de la fase 3 y registrar su identificador.
- [ ] Sincronizar los cambios con el repositorio compartido dentro del flujo de trabajo del equipo.

## Criterios de finalización

La fase 3 se considerará terminada cuando la aplicación arranque en el entorno acordado, permita navegar entre todas las secciones previstas, marque correctamente la selección, no duplique contenido y mantenga separadas las pantallas de la capa de datos. Además, deberá quedar documentada y cumplir los entregables del enunciado una vez contrastados.

## Fuera del alcance de esta fase propuesta

- CRUD conectado a la base de datos y formularios completos.
- Login real, hash de contraseñas y aplicación de permisos.
- Búsquedas, filtros y paginación funcionales.
- Carga inicial de datos e importación desde PokéAPI.
- Migración a MariaDB/MySQL.
- Ejemplares, equipos y combates del segundo proyecto.

Estas funcionalidades se incorporarán en sus fases correspondientes. El siguiente paso inmediato es contrastar el enunciado de la fase 3 y validar el entorno local; después se abordará la interfaz en iteraciones pequeñas.
