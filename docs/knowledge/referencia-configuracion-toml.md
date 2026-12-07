---
type: Reference
title: Referencia completa de configuración TOML
description: Todas las opciones aceptadas por el programa, con tipos, valores predeterminados, configuración local y efectos.
tags: [actual, configuracion, toml, referencia]
status: draft
x_analysis_date: "2026-12-07"
sources:
  - id: config
    resource: ../../src/media_library/config.py
  - id: pipeline
    resource: ../../src/media_library/pipeline_settings.py
  - id: dates
    resource: ../../src/media_library/date_settings.py
  - id: date-audit
    resource: ../../src/media_library/date_audit.py
  - id: video
    resource: ../../src/media_library/video_settings.py
  - id: video-plan
    resource: ../../src/media_library/video_plan.py
  - id: export
    resource: ../../src/media_library/export_settings.py
  - id: delivery
    resource: ../../src/media_library/delivery_settings.py
  - id: template
    resource: ../../media-library.production.example.toml
---
# Alcance y lectura

Este catálogo documenta el comportamiento implementado, contrastado con los
validadores y servicios. Cubre las nueve tablas raíz admitidas: `paths`,
`inventory`, `execution`, `tools`, `pipeline`, `dates`, `video`, `export` y `delivery`.
Una tabla u opción desconocida produce error; no se ignora silenciosamente.
Hay 66 entradas documentadas individualmente, incluyendo el contenedor de
excepciones de fecha; sus doce opciones por archivo se enumeran además por separado.

**Predeterminado** indica el valor si se omite la opción. **Local** refleja
`media-library.toml` al documentarlo; «omitida» no significa desactivada, sino
que se hereda el valor indicado. El archivo local es privado y no se versiona;
en la ruta de Insync se sustituye su cuenta por `<cuenta>` en esta referencia.
La [plantilla de producción](../../media-library.production.example.toml) conserva
las mismas políticas. No se ha modificado la configuración para escribir esta guía.

TOML distingue cadenas (`"auto"`), booleanos (`true`), enteros (`22`), números
decimales (`0.1`) y listas (`["a", "b"]`). No admite `null`: para un valor
predeterminado ausente, omitir la opción. No escribir `"true"` para un booleano.
Los comentarios no cambian la configuración; las claves duplicadas son errores.

La configuración efectiva queda congelada por ejecución. Para `--resume` debe
coincidir con la del manifiesto: añadir tablas o cambiar opciones puede impedir
reanudar, aunque parezcan equivalentes. Las decisiones tomadas durante una pausa
se guardan en el estado de esa ejecución, no se escriben en el TOML.

## Tablas omitidas y prioridades

- `[paths]` y sus cuatro rutas son obligatorias.
- Las demás tablas son opcionales. Dentro de una tabla se completan los valores
  omitidos con los predeterminados descritos abajo.
- Sin `[pipeline]`, el orquestador usa sus modos predeterminados. La representación
  del núcleo omite esa tabla para conservar compatibilidad con manifiestos antiguos.
- Sin `[dates]`, `[video]` o `[export]`, sus servicios usan las políticas predeterminadas.
- Sin `[delivery]`, el servicio usa manual si `pipeline.modes.delivery="manual"`;
  en los demás casos considera la entrega deshabilitada. Para una entrega CLI
  configurar explícitamente las dos tablas y su correspondencia.
- Las decisiones de fecha se combinan en este orden: valores globales, excepción
  de `dates.files` y decisión persistente de la pausa. El último valor prevalece.

# Rutas: `[paths]`

Las rutas admiten `~`, se resuelven respecto a la carpeta del TOML y se normalizan
resolviendo enlaces. No se expanden variables como `$HOME` o `${VARIABLE}`.
Origen, workspace, archivo y exportación deben ser disjuntos, incluso tras
normalizar mayúsculas/Unicode; tampoco pueden contenerse unos a otros.
Las rutas de estado/backup de entrega se añaden a esa misma comprobación.

### `paths.source`

- **Tipo:** cadena no vacía. **Predeterminado:** obligatorio.
- **Local:** `~/Insync/<cuenta>/Google Drive/Fotitos`.
- Raíz que inventaría el programa. Debe existir como directorio legible y
  recorrible. Las rutas relativas del alcance, las excepciones de fecha y los
  derivados parten de aquí. Mantener Fotitos como raíz conserva el prefijo del año.

### `paths.workspace`

- **Tipo:** cadena no vacía. **Predeterminado:** obligatorio.
- **Local:** `~/Library/Application Support/media-library-manager/workspace`.
- Guarda runs, manifiestos, journal, planes, informes, candidatos y copias para
  tareas manuales. Es necesario para reanudar; no es una carpeta temporal prescindible.

### `paths.archive`

- **Tipo:** cadena no vacía. **Predeterminado:** obligatorio.
- **Local:** `~/Fotitos_media_library_archive`.
- Conserva backups verificados de originales antes de operaciones que los
  modifican o sustituyen. Se organiza por ejecución y ruta original. También
  puede aportar la fuente de mayor calidad para exportar, si su procedencia y hash constan.

### `paths.export`

- **Tipo:** cadena no vacía. **Predeterminado:** obligatorio.
- **Local:** `~/Fotitos_compressed_to_upload_to_gphotos`.
- Destino de los derivados de carga, manteniendo rutas relativas y años.
  No es la carpeta de originales. Que una salida exista no demuestra que sea
  propia o válida: una salida heredada sin evidencia puede abrir un conflicto.

# Exclusiones: `[inventory]`

### `inventory.exclude`

- **Tipo:** lista de cadenas no vacías; puede estar vacía.
- **Predeterminado:** `[".DS_Store", ".localized", "**/.DS_Store", "**/.localized"]`.
- **Local:** esos cuatro patrones más las exclusiones de raíces que no sean 20xx
  reproducidas en el ejemplo siguiente.
- Se aplican antes de leer los archivos y antes de descender a carpetas. Se
  comparan con la ruta relativa y sus antecesores usando `fnmatchcase`: distingue
  mayúsculas, admite `*`, `?`, clases `[0-9]` y negación `[!2]`. `*` puede abarcar
  barras; no es un glob de shell limitado a un componente. No admite patrones
  absolutos ni componentes `..`. No hay sintaxis de reinclusión con `!` al principio.
- Para conservar también los archivos de macOS, usar `exclude=[]` explícitamente;
  eso puede hacer que aparezcan como archivos no soportados.

En la configuración local:

```toml
[inventory]
exclude = [
  ".DS_Store", ".localized", "**/.DS_Store", "**/.localized",
  "[!2]*", "2[!0]*", "20[!0-9]*", "20[0-9][!0-9]*",
  "2", "20", "20[0-9]", "20[0-9][0-9][!/]*",
]
```

Los últimos ocho patrones excluyen nombres raíz que no sean exactamente 20xx.
`[!/]` evita confundir el quinto carácter de un nombre como `2026 copia` con
la barra de `2026/álbum/foto.jpg`. Camera Uploads queda fuera; las subcarpetas
dentro de un año válido se conservan. Véase la [guía del alcance](configuracion-produccion.md).

# Ejecución: `[execution]`

### `execution.timeout_seconds`

- **Tipo:** entero o decimal positivo y finito; no booleano.
- **Predeterminado:** `60`. **Local:** `3600`.
- Límite por llamada a herramienta externa, no para el recorrido completo.
  Un timeout falla la operación y termina el grupo de procesos. Una hora puede
  ser insuficiente para un vídeo muy largo; no autoriza publicar un resultado parcial.

### `execution.reserve_bytes`

- **Tipo:** entero mayor o igual que cero. **Unidad:** bytes.
- **Predeterminado:** `1048576` (1 MiB). **Local:** `1073741824` (1 GiB).
- Margen de espacio libre que debe quedar además del necesario para las copias.
  Preflight agrupa reservas/estimaciones por volumen y las operaciones comprueban
  espacio antes de escribir. No es un límite al tamaño total de los backups.
  `0` quita el margen adicional, no el espacio necesario para copiar.

# Herramientas: `[tools.<nombre>]`

Se pueden declarar nombres arbitrarios. Los servicios usan específicamente
`exiftool`, `ffprobe`, `ffmpeg` y `HandBrakeCLI`, respetando esas mayúsculas.
Si no están declarados, los servicios intentan encontrar esos nombres en PATH;
las herramientas declaradas se consultan en preflight aunque una etapa esté deshabilitada.
Un nombre adicional no integra automáticamente un servicio nuevo.

## Herramientas de la copia local

| Tabla | executable | version_args | capability_args explícitos | required_capabilities explícitas |
| --- | --- | --- | --- | --- |
| `tools.exiftool` | `.tools/exiftool-13.40/exiftool` | `["-ver"]` | Omitidos | Omitidas |
| `tools.ffprobe` | `/opt/local/bin/ffprobe` | `["-version"]` | `["-h", "full"]` | `["-show_format", "-show_streams", "-print_format"]` |
| `tools.ffmpeg` | `/opt/local/bin/ffmpeg` | `["-version"]` | Omitidos | Omitidas |
| `tools.HandBrakeCLI` | `/usr/local/bin/HandBrakeCLI` | `["--version"]` | Omitidos | Omitidas |

### `tools.<nombre>.executable`

- **Tipo:** cadena no vacía. **Predeterminado:** el propio `<nombre>`.
- **Local:** las cuatro rutas de la tabla anterior.
- Sin barra se busca en PATH. Con barra se resuelve respecto al TOML y se siguen
  enlaces. Aquí **no se expande `~`**, a diferencia de `[paths]`: usar una ruta
  absoluta o relativa como `.tools/exiftool-13.40/exiftool`.

### `tools.<nombre>.version_args`

- **Tipo:** lista de cadenas no vacías; se admite `[]`.
- **Predeterminado:** `["-version"]`. **Local:** los valores de la tabla.
- Argumentos de la consulta de versión. Elegir los apropiados para cada binario:
  ExifTool usa `-ver` y HandBrakeCLI `--version`. Se exige salida correcta del proceso.

### `tools.<nombre>.capability_args`

- **Tipo:** lista de cadenas no vacías; se admite `[]`.
- **Predeterminado:** `["-h", "full"]`. **Local:** explícitos solo en ffprobe.
- Argumentos de la consulta de ayuda/capacidades. Preflight solo ejecuta esta
  consulta cuando `required_capabilities` no está vacía; no añade argumentos
  de medios ni interpreta comandos del shell.

### `tools.<nombre>.required_capabilities`

- **Tipo:** lista de cadenas no vacías. **Predeterminado:** `[]`.
- **Local:** las tres opciones de ffprobe de la tabla; omitida en las otras herramientas.
- Cada cadena debe aparecer literalmente en stdout o stderr de la consulta de
  capacidades. No es una expresión regular. Si falta alguna, preflight falla.
  Una lista vacía omite esa consulta; los servicios pueden realizar comprobaciones
  adicionales de capacidades al operar. Las órdenes configuradas deben ser de consulta:
  el programa pasa los argumentos elegidos, no determina si son inocuos.

# Alcance: `[pipeline]`

### `pipeline.include`

- **Tipo:** lista no vacía de patrones relativos no vacíos, sin componentes `..`.
- **Predeterminado:** `["*"]`. **Local:** `["20[0-9][0-9]/*"]`.
- Selecciona las entradas que avanzarán por las etapas, usando `fnmatchcase` sobre
  la ruta relativa completa. En la copia local admite los años 2000–2099,
  incluido 2027 al crearse. No interpreta números de año ni el año del calendario.
- Se evalúa **después del inventario**. Para no recorrer carpetas ajenas usar
  también `inventory.exclude`. Una lista como `["2026/álbum/*"]` limita las etapas
  a ese álbum, pero por sí sola no evita inventariar las demás carpetas.

### `pipeline.compression_profile`

- **Tipo:** cadena no vacía.
- **Predeterminado literal:** `"archive-720p30 (pendiente de integrar)"`.
- **Local:** omitida.
- Campo heredado descriptivo para adaptadores externos. No controla el perfil
  del servicio real de vídeo; usar `video.profile` y `export.video_profile`.
  El texto heredado del predeterminado no describe el estado actual de implementación.

# Modos: `[pipeline.modes]`

Los valores admitidos son `auto`, `manual` y `disabled`, con la excepción de
import_review indicada abajo. Auto ejecuta el servicio y puede pausar por un
conflicto, una capacidad ausente o una revisión pendiente. Manual muestra
instrucciones y espera, validando después el resultado cuando hay validador.
Disabled omite esa etapa; no resuelve sus requisitos en etapas posteriores.

No se pueden configurar como modos preflight, inventory, plan o close. `--apply`
aprueba el plan, pero no convierte tareas manuales en automáticas ni decide fechas.

### `pipeline.modes.import_review`

- **Valores:** `manual`, `disabled`. **Predeterminado y local:** `manual`.
- Barrera humana previa al inventario para revisar la importación. No copia de
  Dropbox/Drive, no sincroniza Insync ni elimina fotos inútiles automáticamente.
  `auto` se rechaza para esta etapa.

### `pipeline.modes.metadata`

- **Valores:** `auto`, `manual`, `disabled`. **Predeterminado:** `manual`. **Local:** `auto`.
- Lectura, auditoría, corrección selectiva y renombrado según `[dates]`.
  Auto con `dates.policy="review"` sigue solicitando autoridad ante discrepancias.
  Manual usa copias por ID para las herramientas externas y revalida el resultado.

### `pipeline.modes.normalize`

- **Valores:** `auto`, `manual`, `disabled`. **Predeterminado:** `manual`. **Local:** `auto`.
- Normalización real a MP4 mediante remux o recodificación, incluso bajo el umbral
  de compresión. Puede combinarse con compression para una sola recodificación.

### `pipeline.modes.compression`

- **Valores:** `auto`, `manual`, `disabled`. **Predeterminado:** `manual`. **Local:** `auto`.
- Selección y generación de candidatos con las opciones de `[video]`. No implica
  que se sustituyan originales: la publicación corresponde a installation.

### `pipeline.modes.installation`

- **Valores:** `auto`, `manual`, `disabled`. **Predeterminado y local:** `auto`.
- Publica el candidato validado en la biblioteca con backup y recuperación.
  Disabled permite conservar candidatos sin sustituir el original. Auto conserva
  la pausa de revisión visual exigida por un candidato recodificado no aceptado.
  No bloquea las escrituras y renombrados propios de metadata: esa etapa tiene
  su modo independiente. Para una simulación sin modificar medios usar `--dry-run`.

### `pipeline.modes.export`

- **Valores:** `auto`, `manual`, `disabled`. **Predeterminado:** `manual`. **Local:** `auto`.
- Genera/publica los derivados definidos en `[export]`. Manual trabaja sobre la
  fuente registrada de mayor calidad; confirmar no evita la validación del derivado.

### `pipeline.modes.audit`

- **Valores:** `auto`, `manual`, `disabled`. **Predeterminado:** `manual`. **Local:** `auto`.
- Comprueba vigencia, integridad y cobertura de todo el alcance exportado.
  Una entrega necesita esa cobertura; deshabilitar audit no acredita que esté completa.

### `pipeline.modes.delivery`

- **Valores:** `auto`, `manual`, `disabled`. **Predeterminado y local:** `disabled`.
- Debe corresponder a `delivery.mode`: auto para configured-cli, manual para
  manual y disabled para disabled. Deshabilitada completa solo el alcance local.
  La tabla `[delivery]` explícita se valida contra esta correspondencia.

# Fechas: `[dates]`

No se deduce una zona horaria del ordenador ni de una diferencia entre fechas.
Para escribir se exige una fecha completa con zona/offset resueltos; una fecha
parcial puede ser válida como dato y aun así requerir revisión antes de aplicarla.

### `dates.policy`

- **Valores:** `review`, `filename-to-metadata`, `metadata-to-filename`.
- **Predeterminado y local:** `review`.
- Review acepta coincidencias acreditadas y pausa si falta autoridad. Filename-to-metadata
  toma la fecha del nombre para los campos acordados; conserva el nombre salvo
  una acción adicional explícita. Metadata-to-filename elige la fecha de captura
  de los tags y propone el nombre canónico conservando extensión y descripción
  por defecto. Ninguna dirección autoriza sobrescribir un destino ajeno.

### `dates.timezone`

- **Tipo:** cadena con zona IANA válida, por ejemplo `Europe/Madrid`.
- **Predeterminado:** sin zona configurada. **Local:** omitida.
- Interpreta horas sin offset y determina la representación local del nombre y
  los campos locales al escribir. No rellena una zona faltante sin una decisión.
  Con una zona que cambia de horario se comprueban horas inexistentes/ambiguas.

### `dates.fold`

- **Tipo:** entero `0` o `1`.
- **Predeterminado:** sin selección. **Local:** omitida.
- Elige la primera o segunda ocurrencia de una hora local repetida al terminar
  el horario de verano. No arregla una hora inexistente. Ejemplo: Madrid,
  `2026-10-25 02:30:00`, con fold 1 selecciona la segunda ocurrencia.

### `dates.offset`

- **Tipo:** cadena `Z` o `+HH:MM`/`-HH:MM`; el validador admite horas 00–23 y minutos 00–59.
- **Predeterminado:** sin offset configurado. **Local:** omitida.
- Resuelve una hora sin zona mediante un desplazamiento fijo. Con timezone se
  exige que el offset sea coherente con esa zona y fecha; puede desambiguar una
  hora repetida. `+01:00` fijo no equivale a Europe/Madrid durante todo el año.

### `dates.source_tag`

- **Tipo:** cadena no vacía con nombre completo del tag observado.
- **Predeterminado:** sin fuente seleccionada. **Local:** omitida.
- En metadata-to-filename elige una fuente concreta, como `ExifIFD:DateTimeOriginal`
  o `Keys:CreationDate`, cuando existen varias o discrepan. Si falta el tag
  seleccionado se pausa; no se sustituye por otro silenciosamente. No elige
  por sí solo la dirección de la política.

### `dates.date`

- **Tipo:** cadena temporal válida para el parser; admite ISO y fechas EXIF.
- **Predeterminado:** sin fecha explícita. **Local:** omitida.
- Aporta una fecha conocida por el usuario, por ejemplo `2026-11-10T18:59:08+01:00`.
  Se usa con filename-to-metadata o metadata-to-filename; no resuelve automáticamente
  la política review. Admite también año/mes/día parciales como evidencia, pero
  no fabrica la precisión necesaria para escribir. No usar fechas nativas TOML
  sin comillas: esta opción requiere una cadena.

### `dates.allow_create_date_fallback`

- **Tipo:** booleano. **Predeterminado y local:** `false`.
- Permite usar `ExifIFD:CreateDate` como alternativa si no hay una fuente de
  captura preferida utilizable. No lo convierte en DateTimeOriginal ni elimina
  conflictos entre fuentes; esos conflictos siguen necesitando autoridad.

### `dates.quicktime_semantics`

- **Valores:** `unknown`, `utc`, `local`. **Predeterminado y local:** `unknown`.
- Define cómo interpretar campos QuickTime de creación que no incluyen offset.
  Unknown los diagnostica como semántica desconocida; utc los interpreta en UTC;
  local requiere resolver su zona/offset como hora local. No cambia un campo
  Keys:CreationDate que ya incluya su offset ni deduce la semántica del dispositivo.

### `dates.remove_historical`

- **Tipo:** booleano. **Predeterminado y local:** `false`.
- Permite proponer la retirada de prefijos históricos `diff_datetime ` y
  `exif_getting_error ` después de resolver la fecha. No evita auditar esos
  archivos cuando es false ni elimina contenido o el historial de operaciones.

### `dates.discard_description`

- **Tipo:** booleano. **Predeterminado y local:** `false`.
- Autoriza quitar la descripción posterior a la fecha al generar el nombre
  canónico. False conserva esa descripción. No afecta al texto de metadatos ni
  a descripciones de álbumes en Google Photos.

### `dates.set_file_modify_date`

- **Tipo:** booleano. **Predeterminado y local:** `false`.
- Solicita ajustar y verificar la fecha de modificación del filesystem al
  instante seleccionado. Es independiente de los tags EXIF/QuickTime; corregir
  esos tags no activa esta opción automáticamente.
  La ruta automática admite como máximo nueve dígitos de fracción para esta fecha;
  una precisión mayor requiere intervención.

### `dates.set_file_create_date`

- **Tipo:** booleano. **Predeterminado y local:** `false`.
- Solicita ajustar/verificar la fecha de creación del filesystem. La ruta
  acreditada necesita macOS, birthtime y SetFile disponible en PATH, además
  de ExifTool, y exige una fecha con precisión de segundos, sin fracción.
  Si no puede verificarlo, genera incidencia/pausa; no afirma éxito
  por haber cambiado únicamente los tags internos.

### `dates.files."<ruta>"`

- **Tipo:** tabla de excepciones por ruta original relativa al origen, sin `..` ni ruta absoluta.
- **Predeterminado:** ninguna excepción. **Local:** omitida.
- La ruta se compara exactamente, no mediante glob. Debe ir entre comillas para
  conservar puntos, espacios y barras como parte de una sola clave TOML.
  Al reanudar se conserva la identidad original; en una nueva ejecución las
  excepciones deben corresponder a las rutas de entrada de esa nueva ejecución.
- Cada hijo admite las mismas doce opciones de `[dates]`, con idénticos tipos
  y restricciones. Una opción omitida aquí **hereda la global**, no reinicia su
  predeterminado. No admite otra tabla files anidada.

| Opción por archivo | Qué sobrescribe |
| --- | --- |
| `dates.files."<ruta>".policy` | Autoridad de la fecha de ese archivo. |
| `dates.files."<ruta>".timezone` | Zona IANA de ese archivo. |
| `dates.files."<ruta>".fold` | Ocurrencia de una hora repetida. |
| `dates.files."<ruta>".offset` | Offset explícito. |
| `dates.files."<ruta>".source_tag` | Tag elegido para el renombrado. |
| `dates.files."<ruta>".date` | Fecha conocida del archivo. |
| `dates.files."<ruta>".allow_create_date_fallback` | Uso alternativo de CreateDate. |
| `dates.files."<ruta>".quicktime_semantics` | Interpretación de fechas QuickTime sin offset. |
| `dates.files."<ruta>".remove_historical` | Retirada de los prefijos históricos admitidos. |
| `dates.files."<ruta>".discard_description` | Conservación de la descripción del nombre. |
| `dates.files."<ruta>".set_file_modify_date` | Ajuste de la fecha de modificación. |
| `dates.files."<ruta>".set_file_create_date` | Ajuste de la fecha de creación. |

Ejemplo de una excepción conocida y revisada, no aplicada a la copia local:

```toml
[dates.files."2026/album/IMG_0001.JPG"]
policy = "metadata-to-filename"
timezone = "Europe/Madrid"
source_tag = "ExifIFD:DateTimeOriginal"
```

# Vídeo de biblioteca: `[video]`

Estas opciones se usan al normalizar/comprimir y comprobar su publicación.
La exportación tiene perfil, calidad, FPS y revisión propios; hereda otras
opciones técnicas de vídeo como encoder_preset y audio_encoder.

### `video.min_bytes`

- **Tipo:** entero mayor o igual que cero. **Unidad:** bytes.
- **Predeterminado y local:** `50000000` (50 MB decimales).
- Selecciona para compresión tamaños **mayores o iguales** al umbral. `0`
  permite seleccionar cualquier tamaño. No impide normalizar un MOV pequeño;
  tampoco selecciona por bitrate ni por una cantidad fija de vídeos.

### `video.profile`

- **Valores:** `archive-720p30`, `height-720`, `upload-480p30`.
- **Predeterminado y local:** `archive-720p30`.
- Define los límites de geometría visual con rotación aplicada y píxeles cuadrados:
  archive-720p30 usa 1280×720 horizontal, 720×1280 vertical o 720×720 cuadrado;
  upload-480p30 usa 854×480, 480×854 o 480×480. Height-720 limita la altura a 720,
  con ancho proporcional: no equivale a 720×1280 para un vídeo vertical.
  Ninguno amplía ni recorta; se ajusta a dimensiones pares conservando proporción.
  No admite nombres arbitrarios de presets de la interfaz de HandBrake.

### `video.frame_rate_mode`

- **Valores:** `pfr`, `cfr`. **Predeterminado y local:** `pfr`.
- PFR limita a 30 FPS conservando, por ejemplo, 24 FPS de una fuente de 24.
  CFR solicita 30 FPS constantes. El nombre del perfil no sustituye esta elección.
  Las salidas se validan por tiempos y cobertura, no solo por la etiqueta de FPS.

### `video.quality`

- **Tipo:** entero o decimal finito entre 0 y 51, ambos incluidos.
- **Predeterminado y local:** `22`.
- Calidad constante RF del encoder H.264. Un número menor solicita más calidad
  y suele generar archivos mayores; no es un porcentaje ni garantiza un tamaño.
  RF 22 está revisado sobre las muestras documentadas, no sobre todos los lotes.

### `video.encoder_preset`

- **Valores:** `ultrafast`, `superfast`, `veryfast`, `faster`, `fast`, `medium`,
  `slow`, `slower`, `veryslow`. **Predeterminado y local:** `fast`.
- Ajusta velocidad/esfuerzo de codificación. Es el preset del encoder, no un
  perfil completo como Fast 720p30. No cambia por sí solo resolución ni RF.

### `video.audio_encoder`

- **Valores:** `ffmpeg_aac`, `ca_aac`, `av_aac`. **Predeterminado y local:** `ffmpeg_aac`.
- Ffmpeg_aac codifica el audio con FFmpeg y combina la pista sin recodificar de
  nuevo el vídeo de HandBrake. Ca_aac y av_aac requieren que HandBrake los ofrezca
  en ese entorno; que el validador acepte el nombre no garantiza su disponibilidad.
  No añade audio a una fuente sin audio ni habilita políticas de múltiples pistas/surround.

### `video.min_savings_bytes`

- **Tipo:** entero mayor o igual que `1`. **Unidad:** bytes.
- **Predeterminado y local:** `1`.
- Ahorro absoluto mínimo para considerar beneficiosa una compresión. Se exige
  junto con min_savings_ratio y con una salida estrictamente menor. No aplica
  al tamaño de una exportación de carga ni convierte un remux en compresión.

### `video.min_savings_ratio`

- **Tipo:** entero o decimal finito entre 0 y 1, ambos incluidos.
- **Predeterminado y local:** `0.0`.
- Fracción mínima ahorrada: `(bytes_originales - bytes_salida) / bytes_originales`.
  `0.10` exige al menos un 10 %. No significa «la salida pesa el 10 %».
  Se deben cumplir ambos mínimos de ahorro; `0` no permite una salida igual o mayor.

### `video.allow_remux_growth`

- **Tipo:** booleano. **Predeterminado y local:** `false`.
- Autoriza publicar un remux válido aunque crezca por la estructura del contenedor.
  No elimina la validación de paquetes/fechas ni autoriza sustituir por una
  compresión recodificada que no aporte el ahorro exigido.

### `video.historical_policy`

- **Valores:** `review`, `keep`, `process`. **Predeterminado y local:** `review`.
- Trata archivos marcados con ` reduced_size` o ` reduced_video` sin evidencia
  reutilizable. Review pide decisión; keep conserva sin reprocesar; process
  permite volver a planificar su tratamiento. No elimina el historial ni equivale
  a la opción temporal remove_historical, que trata prefijos distintos.

### `video.quality_reviewed`

- **Tipo:** booleano. **Predeterminado y local:** `false`.
- Declara aceptada la revisión visual de los candidatos recodificados de biblioteca.
  False permite generarlos/validarlos, pero mantiene la revisión antes de instalar.
  True es una declaración humana, no un cálculo automático de calidad ni una
  aprobación de vídeos HDR o pistas sin política. Puede decidirse por archivo en la pausa.

# Derivados para carga: `[export]`

### `export.images`

- **Tipo:** booleano. **Predeterminado y local:** `true`.
- Habilita los derivados de imagen. False los excluye de esta receta; no los borra
  del origen ni implica que otras etapas ignoren esas imágenes. La ruta automática
  acreditada es JPEG RGB/L de una imagen; no convierte cualquier formato por activar esta opción.

### `export.videos`

- **Tipo:** booleano. **Predeterminado y local:** `true`.
- Habilita derivados de vídeo. False los excluye de exportación, sin deshabilitar
  la normalización/compresión de la biblioteca si esas etapas están habilitadas.

### `export.image_max_side`

- **Tipo:** entero entre 1 y 1200, ambos incluidos.
- **Predeterminado y local:** `1200`.
- Límite del lado visual mayor en píxeles tras aplicar Orientation EXIF.
  Se conserva proporción y no se amplían imágenes pequeñas. No permite fijar
  una salida de más de 1200 px con esta implementación.

### `export.image_quality`

- **Tipo:** entero entre 1 y 95, ambos incluidos.
- **Predeterminado y local:** `90`.
- Calidad JPEG al renderizar con Pillow. Es independiente del RF de vídeo y
  no garantiza un tamaño concreto. Cambiarla cambia la receta del derivado.

### `export.color_policy`

- **Valor admitido:** `preserve-icc`. **Predeterminado y local:** `preserve-icc`.
- Conserva el perfil ICC existente y valida su hash. No crea un perfil si no lo
  había ni habilita una conversión arbitraria de modos/color, como CMYK a RGB.

### `export.video_profile`

- **Valores:** `upload-480p30`, `archive-720p30`, `height-720`.
- **Predeterminado y local:** `upload-480p30`.
- Geometría del derivado de carga, independiente de video.profile. Los límites
  son los descritos en video.profile. Una fuente ya compatible puede copiarse
  sin recodificar, pero se sigue validando su correspondencia y sus fechas.

### `export.video_quality`

- **Tipo:** entero entre 0 y 51, ambos incluidos.
- **Predeterminado y local:** `22`.
- RF de la recodificación del derivado de carga. No cambia la copia de biblioteca.
  A diferencia de video.quality, esta opción solo acepta enteros. No se exige
  ahorro frente al original para publicar una exportación conforme a su receta.

### `export.video_frame_rate_mode`

- **Valores:** `pfr`, `cfr`. **Predeterminado y local:** `pfr`.
- Política hasta 30 FPS PFR o 30 FPS CFR para el derivado. Es independiente de
  video.frame_rate_mode. Una copia sin recodificar solo sirve si cumple también esta política.

### `export.video_quality_reviewed`

- **Tipo:** booleano. **Predeterminado y local:** `false`.
- Declara la revisión visual de los nuevos derivados de vídeo recodificados
  para carga. Es distinta de video.quality_reviewed. En la pausa se registra
  como `export_quality_reviewed=true`; una copia compatible no recodificada
  no requiere esa aceptación de una nueva recodificación.

### `export.require_capture_date`

- **Tipo:** booleano. **Predeterminado y local:** `true`.
- Impide exportar con fecha de captura requerida sin resolver. False permite
  que esta etapa no la exija y la ausencia queda reportada; no aporta una fecha
  inventada ni desactiva requisitos de metadata, vídeo o entrega.

### `export.use_archived_original`

- **Tipo:** booleano. **Predeterminado y local:** `true`.
- Permite usar el original de mayor calidad registrado y verificado del archivo
  para evitar comprimir de nuevo una copia ya reducida. No busca arbitrariamente
  por basename en backups ajenos. Si la fuente registrada falta o cambió, abre
  conflicto; false elige la fuente actual según la procedencia permitida.

# Entrega: `[delivery]`

Estas opciones no son las claves de `adapter.json` del wrapper gphotos ni las de
la configuración HJSON del uploader. Véanse el [protocolo CLI](../delivery-protocol.md)
y el [ensayo de Google Photos](ensayo-google-photos.md) para esos archivos separados.

### `delivery.mode`

- **Valores:** `disabled`, `manual`, `configured-cli`.
- **Predeterminado y local:** `disabled`.
- Disabled declara alcance local. Manual prepara un scope y espera declaración
  después de la acción externa. Configured-cli ejecuta un cliente compatible
  con el protocolo y con alcance limitado, no cualquier comando de subida.
  Debe corresponder a pipeline.modes.delivery según la tabla siguiente.

| delivery.mode | pipeline.modes.delivery |
| --- | --- |
| `disabled` | `disabled` |
| `manual` | `manual` |
| `configured-cli` | `auto` |

### `delivery.allow_cli`

- **Tipo:** booleano. **Predeterminado:** `false`. **Local:** omitida.
- Opt-in obligatorio para configured-cli. True no basta: hacen falta ejecutable,
  argumentos, alcance, destino explícito y preflight de capacidad/autenticación.

### `delivery.executable`

- **Tipo:** cadena no vacía. **Predeterminado:** sin ejecutable. **Local:** omitida.
- Ejecutable del cliente o intérprete del wrapper. Sin barra usa PATH; con barra
  se convierte en ruta absoluta respecto al TOML, conservando el enlace del
  Python de un entorno virtual. No expande `~`; usar ruta absoluta o relativa.
  No debe ser gphotos-uploader-cli directamente, pues ese binario no habla el protocolo.

### `delivery.args`

- **Tipo:** lista de cadenas no vacías. **Predeterminado:** `[]`. **Local:** omitida.
- Argumentos para enviar. En configured-cli debe incluir `"{scope}"` como elemento
  completo de la lista; `"--scope={scope}"` por sí solo no cumple esa comprobación.
  Solo admite placeholders scope, receipts, state y job. Se ejecuta sin shell:
  no se expanden comodines, `$VARIABLE`, pipes ni `&&`.
- scope es el manifiesto con copias aprobadas; receipts, el destino de recibos;
  state, el directorio configurado del cliente; job, el identificador de entrega.
  No poner contraseñas/tokens en argumentos; usar autenticación externa.

### `delivery.capability_args`

- **Tipo:** lista de cadenas no vacías; debe contener argumentos para configured-cli.
- **Predeterminado:** `["--capabilities"]`. **Local:** omitida.
- Consulta que debe devolver el JSON de protocolo, versión y alcance manifest-only.
  Si se invoca mediante Python, incluir aquí `-m` y el módulo del wrapper,
  como en la guía del protocolo. No es la opción tools.*.capability_args.

### `delivery.auth_args`

- **Tipo:** lista de cadenas no vacías; debe contener argumentos para configured-cli.
- **Predeterminado:** `["--auth-check"]`. **Local:** omitida.
- Consulta que acredita autenticación y alcance para el alias target según el
  protocolo. No es el inicio interactivo de OAuth. El wrapper gphotos necesita
  recibir también state, scope y target, y tener su sesión preparada externamente.

### `delivery.state_dir`

- **Tipo:** cadena de ruta no vacía.
- **Predeterminado:** sin directorio. **Local:** omitida.
- Estado del cliente que debe respaldarse tras acreditar entrega. Admite `~`
  y rutas relativas al TOML, resolviendo enlaces. Debe configurarse junto con
  backup_dir y ser disjunto de todas las raíces y del propio backup.
  En el wrapper contiene el perfil privado y los tokens cifrados; no versionarlo.
  El contrato genérico permite omitir la pareja; el wrapper gphotos documentado
  necesita su estado preparado, por lo que también se configura su backup.

### `delivery.backup_dir`

- **Tipo:** cadena de ruta no vacía.
- **Predeterminado:** sin directorio. **Local:** omitida.
- Destino del backup privado del estado del cliente, por run/job, verificado
  por hashes. Requiere state_dir. Si falla después de una entrega acreditada,
  reanudar reintenta el backup, no el envío. El backup del uploader no sustituye
  paths.archive, que conserva los medios originales.

### `delivery.require_capture_date`

- **Tipo:** booleano. **Predeterminado y local:** `true`.
- Impide entregar el alcance si alguno de sus derivados no tiene fecha conocida.
  False solo relaja esta condición de entrega; no elimina la auditoría global
  ni los requisitos de fecha de las etapas anteriores.

### `delivery.target`

- **Tipo:** alias no secreto de 1–100 caracteres: letras ASCII, números, `_`, `.`, `:` o `-`.
- **Predeterminado:** `manual`. **Local:** `fotitos-production-local`.
- Identifica el destino para el preflight y la reconciliación entre ejecuciones.
  Configured-cli exige declararlo explícitamente. No es una dirección de correo,
  URL, contraseña ni autenticación de la cuenta. Cambiar el alias no debe usarse
  para eludir una entrega incierta; hay que reconciliar la evidencia anterior.

# Qué no es una opción de este TOML

- `--dry-run`, `--apply`, `--resume` y `--recover-stale-lock` son argumentos de consola.
- `authority`, `output`, `delivery_confirmed`, `delivery_resolution` y
  `export_quality_reviewed` son decisiones de pausa, no claves raíz ni tablas nuevas.
- `quality_reviewed`, `historical_policy` y `allow_remux_growth` sí tienen las
  opciones TOML de vídeo documentadas; sus decisiones durante una pausa afectan
  al archivo/ejecución correspondiente.
- El TOML no permite elegir cualquier encoder, añadir políticas HDR/múltiples
  pistas ni configurar las tolerancias internas de validación. Los casos sin
  política acreditada conservan su incidencia/pausa.
- La configuración no convierte una prueba con muestras en aprobación de nuevos
  lotes ni acredita presencia remota por el mero código cero de un uploader.
