---
type: Reference
title: Ensayo local de Attributes, Rename y Photos
description: Comparación técnica y confirmaciones humanas sobre seis muestras sintéticas, con diferencias y límites.
tags: [actual, fechas, compatibilidad, ensayo]
status: draft
x_analysis_date: "2026-12-05"
sources:
  - id: evidence
    resource: evidence/compatibilidad-apps-2026-12-05.json
    title: Matriz del ensayo y procedencia de las observaciones
  - id: task
    resource: ../../openspec/changes/archive/2026-12-07-metadata-and-naming/tasks.md
  - id: service
    resource: ../../src/media_library/metadata_stage.py
  - id: settings
    resource: herramientas-externas.md
---
# Resultado

El ensayo de la tarea 3.3 se ha ejecutado: seis muestras sintéticas JPEG, MP4
y MOV, cada formato en invierno y verano, comparando el servicio con las apps
configuradas según las capturas del usuario. Hay coincidencia de nombres y de
las fechas mostradas en Photos para estas muestras. **Los conjuntos de metadatos
no son idénticos y no se afirma equivalencia universal con Brute Force.** Se
conserva la alternativa manual; no se modificó código de producción.[^evidence]

Versiones instaladas registradas: macOS 15.8.3 (24H241), Attributes 7.42,
Rename 12.25, Photos 10.0 (770.0.181) y ExifTool 13.40. El servicio se ejecutó
realmente sobre copias; las apps fueron operadas por el usuario. Las muestras,
fototecas y capturas JSON completas permanecen fuera del repositorio. La matriz
versionada contiene resultados, hashes y nombres de las evidencias locales,
sin medios ni rutas personales.[^evidence]

# Casos y controles

Las fechas son artificiales y conocidas desde la preparación. Se declara
Europe/Madrid para fechas locales y semántica UTC para QuickTime; no se deduce
la captura del reloj del ordenador ni de su filesystem.

| Caso en cada rama | Fecha local | Hora local | Offset conocido |
| --- | --- | --- | --- |
| JPEG invierno | 15/01/2026 | 12:00:00 | +01:00 |
| MP4 invierno | 15/01/2026 | 12:10:00 | +01:00 |
| MOV invierno | 15/01/2026 | 12:20:00 | +01:00 |
| JPEG verano | 15/07/2026 | 12:00:00 | +02:00 |
| MP4 verano | 15/07/2026 | 12:10:00 | +02:00 |
| MOV verano | 15/07/2026 | 12:20:00 | +02:00 |

Para Photos se crearon copias con nombres sin fecha de captura y fechas de
creación/modificación del filesystem fijadas a 2001. SHA-256 acreditó que esas
copias conservaban todos los bytes y metadatos embebidos de cada fuente. Las
ramas se importaron en dos fototecas de prueba separadas.[^evidence]

# Comprobación técnica

1. Attributes: lectura de todos los tags antes/después con ExifTool agrupado,
   comparación con la salida del servicio y normalización de los sufijos CopyN
   al comparar familias. Las seis muestras conservan el contenido JPEG codificado
   o los paquetes de vídeo/audio, con decodificación real satisfactoria. Sus
   fechas de creación y modificación coinciden con el instante esperado.
2. Rename: dos ramas de seis archivos, procedentes del script y de Attributes,
   con nombres iniciales sin fecha. Los doce nombres coinciden con la tabla
   esperada y con las referencias del servicio. SHA-256 acredita conservación
   de todos los bytes, incluidos metadatos. También se conservaron mtime y
   birthtime de cada copia durante el renombrado.
3. El servicio renombró correctamente las seis copias procedentes de Attributes,
   además de su propia rama. Las referencias de escritura y renombrado terminaron
   con código 0.[^evidence]

Attributes usó fecha del nombre, patrón `YYYY-MM-DD hh.mm.ss`, reloj de 24 h,
escritura de creación/modificación del archivo, DateTimeOriginal y
DateTimeDigitized en imágenes y Apple Photos Brute Force Mode en vídeos.
Rename usó Content Creation Date, fecha `YYYY-MM-DD`, hora `HH.MM.SS`, formato
Date Time y cambio del nombre sin extensión.[^settings]

# Diferencias de metadatos observadas

- JPEG: Attributes escribió DateTimeOriginal sin offsets embebidos y
  XMP-exif:DateTimeDigitized; no apareció ExifIFD:CreateDate. El servicio escribió
  ExifIFD:CreateDate y offsets Original/Digitized. La comparación temporal de
  esos JPEG de Attributes necesita la zona declarada.
- MP4/MOV: ambas ramas tienen fechas de creación QuickTime y Keys coherentes
  con el instante conocido. Attributes añadió fechas XMP, ItemList y UserData,
  y actualizó fechas de modificación del contenedor/pistas que el servicio
  conserva por su política selectiva. Cambiaron desplazamientos estructurales
  del contenedor, conservándose los paquetes codificados.

Estas diferencias están registradas en la matriz; la coincidencia visual de
Photos no las elimina ni justifica copiar indiscriminadamente tags estructurales
entre vídeos.[^evidence]

# Confirmación humana de Photos y límites

El usuario confirmó la tabla esperada tras solicitarle revisar cada elemento
con Información (⌘I): «Todo correcto» para los seis del script y «coinciden» para
los seis de Attributes. Son doce coincidencias **declaradas por el usuario**,
en el contexto Europe/Madrid solicitado. El agente no leyó la interfaz ni la
base de datos y no midió independientemente la zona mostrada por Photos. No se
presentan esas declaraciones como pruebas automatizadas.[^evidence]

El ensayo cubre solo estas muestras, versiones y zona: no cubre otros formatos,
horas DST ambiguas/inexistentes, viajes ni otros fabricantes. Tampoco acredita
sincronización iCloud/Google Photos ni reemplaza la revisión de nuevos lotes.
La tarea consiste en ensayar y conservar la alternativa manual si la equivalencia
no se demuestra: ese trabajo queda realizado con la conclusión limitada anterior.
La automatización mantiene su escritura selectiva y su recorrido manual para
casos no acreditados; el cambio está archivado con esos límites.[^task][^service]

[^evidence]: [Matriz de resultados y procedencia](evidence/compatibilidad-apps-2026-12-05.json).
[^task]: [Tareas de metadata-and-naming](../../openspec/changes/archive/2026-12-07-metadata-and-naming/tasks.md).
[^service]: [Servicio de metadatos y alternativa manual](../../src/media_library/metadata_stage.py).
[^settings]: [Transcripción de las capturas](herramientas-externas.md).
