---
type: Reference
title: Verificación del núcleo y servicios de medios
description: Pruebas locales, revisiones humanas y ensayo remoto con alcance limitado de las cinco propuestas.
tags: [verificacion, tests, seguridad, documentacion]
status: draft
x_analysis_date: "2026-11-15"
sources:
  - id: tests
    resource: ../../tests/
    title: Tests ejecutables del núcleo
  - id: core
    resource: nucleo-seguro.md
    title: Comportamiento implementado y límites
  - id: history
    resource: auditoria-actual.md
    title: Evidencia histórica de nombres y fechas
  - id: scope
    resource: alcance.md
  - id: pipeline
    resource: pipeline-reanudable.md
  - id: dates
    resource: fechas-nombres.md
  - id: video
    resource: video-validado.md
  - id: export
    resource: exportacion-entrega.md
---
# Comprobaciones del 2026-11-15

Las cifras de esta sección describen la implementación inicial. Las regresiones
y comprobaciones posteriores están en [correcciones de la revisión](correcciones-revision.md).

La revisión posterior corrigió los seis fallos reproducidos. El cierre pasó
236 pruebas rápidas y 72 integraciones locales sin omisiones (30 y 11 casos nuevos,
respectivamente). Las herramientas y el volumen sintético son los indicados abajo;
el transporte remoto sigue simulado. Se repitieron también los siete casos A/V
tras reforzar la comprobación de que los fixtures contienen edit lists y conservan
sus offsets. Pasaron pip check, el frontmatter de 16 conceptos OKF, los enlaces
Markdown locales y la validación estricta de las cinco propuestas. No se probaron escritores
externos en las ventanas de publicación ni pérdida física de alimentación.

La revisión posterior de historial ilegible añadió cinco contratos y cuatro
integraciones Z/A/B con derivado reutilizado: fallaban antes de corregir y pasan
después, con contador de envío conservado en uno y recuperación explícita.
Pasaron las 14 integraciones de entrega, los 31 contratos y la suite rápida de 241 casos. El transporte
sigue siendo un cliente local simulado. Véase la evidencia por hallazgo en
[correcciones de revisión](correcciones-revision.md).

La corrección posterior de vídeo truncado añadió siete contratos rápidos (seis
de cobertura y uno de recuperación v1) y ocho integraciones PFR/CFR ×
automático/manual con audio completo. Antes de corregir, las cuatro variantes
truncadas se publicaban y el ready v1 omitía revalidarse. Los cuatro candidatos
válidos próximos siguieron pasando. Después pasaron 248 pruebas rápidas y las
15 integraciones A/V con herramientas reales; el candidato truncado no se publica
y el original no se retira al reanudar. La revisión visual no se declara realizada.

El cierre conjunto de estos dos P1 pasó **248 pruebas rápidas y 84 integraciones
locales, sin omisiones**: 12 casos nuevos de cada grupo respecto a los seis commits
anteriores. Incluye publicación/recuperación en HFS+ sintético, ExifTool 13.40,
FFmpeg/ffprobe 9.0.2, HandBrakeCLI 1.11.2 y transporte remoto simulado. Pasaron
la validación estricta de las cinco propuestas, `pip check`, frontmatter de los
16 conceptos OKF y sus enlaces/recursos locales. No se reproducen por ello las
ventanas con escritores externos ni pérdida física de alimentación.

La selección de antecedentes ya no excluye jobs por cabeceras source/archive ni
por un target sin acreditar. Se añadió la regla de alcance/payload y configuración
completa vinculados a las huellas del job, con doce contratos rápidos y cinco
integraciones del comando completo. Las tres variantes Z/A/B fallaban antes con
contador 1 → 2 y pasan después con contador 1, sin preflight bajo bloqueo; recuperar
la cabecera no renueva reintentos consumidos. Dos historiales independientes
(alcance y alias acreditado) continúan admitidos. Véase [autoridad de antecedentes](exportacion-entrega.md#autoridad-al-seleccionar-antecedentes).

El cierre de esta corrección pasó **260 pruebas rápidas y 89 integraciones
locales sin omisiones**, incluidos 43 contratos y 19 integraciones de entrega,
geometría/PFR/CFR/A/V y recuperación entre volúmenes sintéticos. Código de vídeo
sin cambios. Pasaron OpenSpec estricto, pip check, los 16 conceptos OKF y sus
enlaces/recursos locales. No se ha ejecutado el piloto ni completado revisiones
humanas o remotas. Las huellas no autentican una edición coordinada del estado;
escritores externos y pérdida física de alimentación siguen sin reproducir.

| Comprobación | Resultado y alcance |
| --- | --- |
| Instalación | Venv temporal con Python 3.12.15 y pytest 9.2.0; importación desde otra carpeta y `pip check` correctos. Wheel construido con dependencias de build aisladas; preset JSON importable desde el wheel fuera del repositorio. |
| Suite rápida | 206 pruebas pasadas con `python -m pytest`: las 173 anteriores y 33 de recetas/procedencia, publicación, entrega y regresiones; las 61 integraciones se excluyen por marca. |
| Integraciones locales | 61 pasadas con `python -m pytest -m integration`: 45 previas y 16 nuevas. Herramientas reales: Pillow 12.3.0, ExifTool 13.40, FFmpeg/ffprobe 9.0.2 y HandBrake 1.11.2. En entrega, transporte remoto simulado; ninguna omisión. |
| Configuración | Rutas relativas al TOML, solapamientos por symlinks/mayúsculas, permisos, capacidades y estimación de espacio agregado por volumen. Preflight sin crear destinos. |
| Inventario y procesos | Profundidades variadas, formatos independientes del nombre, mismo basename/bytes con IDs distintos, Unicode, nombres especiales literales, ilegibles, FIFOs, symlinks, timeout, no cero y parcial sin publicar. |
| Backups y recuperación | Hash, conflictos de destino/backup/temporal, cambios externos antes y después del backup, falta de espacio y fallo de copia parcial sin tocar el original. |
| Persistencia e interrupción | Fallos de guardado antes/después de publicación, snapshots anterior/nuevo completos, replay del journal, cola incompleta, corrupción rechazada, bloqueo concurrente y obsoleto, salida abrupta real, restauración interrumpida. |
| Integridad del estado | Versiones desconocidas y configuración distinta se rechazan; no se sigue un journal enlazado; las operaciones acreditadas no repiten el productor. |
| Orquestador | CLI instalada desde otra carpeta, alcance y dependencias por archivo, simulación sin copias/mutadores ni espera, aprobación única, EOF/no TTY, decisiones persistentes, confirmación con revalidación y declaración web diferenciada. |
| Recuperación del pipeline | Interrupciones al planificar y antes/después de publicar, fallo de guardado tras publicación, Ctrl+C y SIGHUP reales durante espera TTY, sin repetir productores acreditados. |
| Recorrido manual y servicios | Dos homónimos con copias, IDs y backups separados; un pendiente no bloquea el otro; renombrados asociados por huella/decisión. Recorrido completo con servicios simulados e instalación segura real. |
| Fechas | Coincidencias, discrepancia de 2 h 59 min, ISO/EXIF, offsets y fracciones, precisión parcial sin completar, fechas inválidas/ausentes y errores por archivo aislados. Calendario parcial comparado en la zona declarada. |
| Zona y DST | Sin inferir la zona del host; fold 0/1 del invierno releído en UTC con ExifTool real, verano, hora inexistente que exige otra fecha y offsets contradictorios diagnosticados. |
| Escritura selectiva | JPEG y MP4/MOV sintéticos con ExifTool real: campos objetivo releídos, fracciones conservadas, metadatos ajenos extraídos y contenido codificado iguales, legibilidad decodificada. FileModifyDate y FileCreateDate comprobados por separado en macOS con SetFile, también después de renombrar. |
| Nombres y recuperación | Reservas, sufijos, ciclos y mayúsculas/Unicode, prefijos históricos y cambios externos. Integración de ciclo de dos nombres y cinco puntos de interrupción; reanudación sin repetir escrituras, backups íntegros y segunda ejecución sin mutaciones. |
| Vídeo | Horizontal 1920×1080 →1280×720, vertical 1080×1920 →720×1280, matriz rotada, SAR 4:3, 24/60 FPS PFR y CFR 30; pistas silenciosas/audio real, MP4 y MOV, remux de paquetes íntegros y fechas releídas. |
| Seguridad de vídeo | Manual correcto/corrupto revalidado, revisión visual como declaración separada, HDR/múltiples pistas pendientes, resultado realmente mayor y ahorro mínimo no alcanzado, dos álbumes con una colisión y temporales independientes. |
| Otro volumen | Imagen HFS+ sintética de 64 MB montada en temporal, con st_dev distinto del origen. Workspace y archivo en ella; ocho interrupciones hasta limpieza, con original/salida/backup íntegros y una sola codificación al reanudar. |
| Exportación | JPEG orientados 1/6/8, ICC y dimensiones EXIF, sin EXIF, años/álbumes homónimos, recetas cambiadas, destino ajeno y propio parcial, modo manual por ID. Vídeo vertical con audio desde original archivado y fuente compatible copiada sin recodificar. |
| Vigencia y procedencia | Revalidación por receta/hash; renovación conserva el destino anterior. Segunda ejecución sin render/codificación. Nuevas correcciones de metadata y otra raíz de export mantienen el vínculo con el original, sin escrituras CopyN innecesarias. |
| Entrega simulada | Cliente Python local sin red: alcance completo, zero sin recibos, recibos parciales/incorrectos, fallo, interrupción incierta, protección entre ejecuciones/cambio de comando y backup posterior sin repetir submit. Secretos sintéticos ausentes de manifiesto, journal e informes; permisos privados comprobados. |
| Recorrido completo | Todos los adaptadores locales reales con transporte remoto simulado: importación humana, metadata, vídeo, instalación, exportación, auditoría, entrega y backup. Pausas separadas de revisión visual 720p/carga bloquean entrega hasta declaración; no se atribuye calidad humana al test. |
| OpenSpec 2.0.0 | Cinco especificaciones vigentes válidas en modo estricto y cinco cambios archivados. Metadata 3.3, vídeo 3.4 y entrega 2.3 conservan su alcance limitado. |
| Documentación | Frontmatter OKF parseable, índices/log reservados, versión 0.2 y destinos de enlaces Markdown locales existentes. |
| Git | Commits descriptivos en `changes-by-codex`, con push tras cada commit; upstream configurado, sin force push. |

Las integraciones generan un vídeo mínimo con FFmpeg, verifican contenedor/codec
con ffprobe y ejercitan los tags del adaptador histórico. La segunda prepara un
candidato real con HandBrake, valida stream/duración y lo publica mediante el
núcleo, comprobando que el origen permanece intacto. Estos dos casos del núcleo
no acreditan por sí solos el perfil nuevo ni exigen tamaño exacto de salida.[^tests]

Los 37 casos del orquestador prueban el control del proceso. Los adaptadores simulados solo se inyectan
en tests; el comando de producción conserva los pendientes si falta un validador.
Las pruebas de señales usan un proceso real con pseudo-terminal y comprueban
código 130, estado guardado y bloqueo liberado. Las correcciones manuales son
de contenido sintético y los renombrados se asocian sin adivinar por basename.[^pipeline]

Las 18 integraciones nuevas de metadata ejercitan herramientas reales: 5 casos
del escritor/atributos y 13 del pipeline. Comprueban ambas direcciones, copias
corregidas manualmente y revalidadas, decisiones persistentes, prefijos,
idempotencia y recuperación. Los 9 tests rápidos de contrato ExifTool usan datos/fallos simulados;
no se cuentan como prueba de compatibilidad real.[^dates]

Los 25 casos nuevos de vídeo son 9 de perfil/pipeline y 16 de pausas/fallos y
recuperación. Se han usado los codificadores y lectores reales. La corrupción
manual conserva contenedor/cabeceras y rompe un paquete de vídeo: ffprobe puede
inspeccionarlo y la decodificación impide publicar, aunque el candidato sea menor.
La revisión visual declarada por los tests prueba solo el protocolo, no calidad.
El AAC predeterminado de FFmpeg pasó; el ca_aac de Apple falló al inicializar en
este entorno y no se presenta como integración compatible.[^video]

Los 16 casos nuevos de integración son 4 de JPEG, 6 de exportación y 6 del
recorrido/entrega. Los 18 contratos rápidos de entrega usan transporte y validador
de medios simulados para aislar fallos. No prueban compatibilidad con Google
Photos. Las integraciones del recorrido sí usan medios/validadores/codificadores
reales, con un stub local de cliente remoto identificado como tal.[^export]
Tras reforzar la conservación de la revisión de decisiones durante una reparación,
se repitieron la suite rápida completa, los 18 contratos de entrega y la integración
de reparación afectada: una resolución de reintento consumida sigue consumida.

Las interrupciones parametrizadas cubren intención, backup, intención de
publicación, publicación y confirmación para replace/rename/export cuando
corresponde. Una prueba termina un proceso mediante `os._exit` justo después
de reemplazar el medio, sin limpiar el bloqueo ni confirmar el resultado. La
recuperación requiere reconocer el bloqueo obsoleto y acredita la publicación
por hash/backup sin volver a transformar el archivo.[^tests]

# Comandos reproducibles

Desde la raíz, con Python >=3.11 y las herramientas opcionales en PATH:

```sh
python3 -m venv .venv-core
. .venv-core/bin/activate
python -m pip install -e '.[dev,images]'
python -m pytest
python -m pytest -m integration
python -m pip check
npx --yes --package @fission-ai/openspec@2.0.0 openspec validate safe-execution-core --strict --no-interactive
npx --yes --package @fission-ai/openspec@2.0.0 openspec validate resumable-pipeline --strict --no-interactive
npx --yes --package @fission-ai/openspec@2.0.0 openspec validate metadata-and-naming --strict --no-interactive
npx --yes --package @fission-ai/openspec@2.0.0 openspec validate validated-video-compression --strict --no-interactive
npx --yes --package @fission-ai/openspec@2.0.0 openspec validate verified-export-and-delivery --strict --no-interactive
git diff --check
```

Las integraciones se omiten con motivo si falta Pillow, ExifTool, FFmpeg, ffprobe o HandBrakeCLI;
una omisión no acredita compatibilidad. La sesión utilizó OpenSpec 2.0.0 desde
la caché npm local y un entorno Python en `/private/tmp`, sin instalar herramientas
globales. ExifTool 13.40 se extrajo del repositorio oficial en `/private/tmp`;
los tests lo seleccionaron con `MEDIA_LIBRARY_EXIFTOOL=/ruta/exiftool`.
Esa variable es exclusiva de tests: el producto usa PATH o `[tools.exiftool]`.
Las ocho pruebas entre volúmenes requieren `MEDIA_LIBRARY_TEST_VOLUME` apuntando
a un volumen temporal aislado con dispositivo distinto; sin él se omiten con
motivo y no acreditan esa recuperación. En esta sesión se creó/montó una imagen
HFS+ sintética bajo `/private/tmp` y se indicó su punto de montaje al ejecutar
las 61 integraciones. No usar una ruta que contenga medios personales.
La estructura OKF y los enlaces se revisaron mediante una comprobación
puntual con el parser YAML local; no se añadió un validador al producto.

# Evidencia histórica y trabajo pendiente

Las tres anomalías reproducidas el 2026-11-13 (igualdad de vídeo rechazada,
diferencia de 2 h 59 min aceptada como zona y patrón 16 sin aplicar) corresponden
a los scripts históricos. El servicio nuevo usa comparación por precisión/zona
y mantiene las fechas parciales pendientes de una decisión; esas regresiones
están cubiertas. No se ha cambiado la lógica temporal de los scripts antiguos.
Las fichas históricas señalan los adaptadores que sí cambiaron:
contador sin shell, procesos comprobados y movimientos compartidos sin errores
ocultos.[^history]

No se ha usado la biblioteca personal, la Papelera, credenciales ni cargas
remotas. Los originales de las pruebas son sintéticos y viven en temporales.
No se han probado fallos físicos de alimentación, discos físicos distintos,
ACL/resource forks, ni bloqueo entre máquinas. La recuperación se acredita en
el sistema local; las operaciones comparan huellas frente a cambios externos,
pero otros editores no participan en el bloqueo del programa.[^core]

ExifTool está acreditado en los formatos indicados; no se acredita escritura
universal PNG/GIF/HEIC. El [ensayo de apps de 3.3](ensayo-apps.md) está registrado:
seis muestras sintéticas, doce nombres comprobados y doce coincidencias de
fecha/hora declaradas por el usuario en dos fototecas de prueba. No se leyó
automáticamente la interfaz ni se midió independientemente su zona. Los tags
difieren y se conserva la alternativa manual, sin equivalencia universal Brute Force.
La orientación y el perfil de vídeo tienen validación técnica real. La
[revisión visual RF 22](revision-visual-rf22.md) registra siete muestras de
biblioteca aceptadas por el usuario, con versiones, hashes y diferencias frente
a la captura. La aceptación no se extiende automáticamente a otros lotes. HDR/pistas avanzadas conservan
pausa sin política. Exportación local, auditoría, protocolo y backup ya están
implementados. La evaluación inicial de gphotos-uploader-cli 6.0.0 fue por
código/versionado, sin autenticar ni ejecutar push. El ensayo del 7 de diciembre
ya autenticó y completó dos envíos de alcances distintos: primero la imagen y,
tras corregir el filtro, solo el vídeo pendiente. Se conserva el historial parcial.
El wrapper limitado al manifiesto está implementado y probado localmente. Su
tarea 2.3 está verificada con cuenta/lote sintético autorizados, fechas exactas
por API, reproducción aceptada por el usuario y recuperación del backup sin
nuevos envíos. El [procedimiento](ensayo-google-photos.md) conserva evidencia y límites.
No se presentan
servicios simulados ni declaraciones humanas como validaciones reales superadas.
Los documentos siguen en `draft`: confirmar las muestras no equivale a aprobar
toda la documentación.[^scope]

# Estado de las cinco propuestas

| Propuesta | Implementación/verificación | Pendiente humano o remoto |
| --- | --- | --- |
| safe-execution-core | 15/15: núcleo y regresiones de bloqueo por identidad y propiedad de publicación. | Sin tarea de implementación pendiente; límites de filesystem/bloqueo documentados. |
| resumable-pipeline | 11/11: comando, alcance, aprobación, pausas, señales, reanudación e informes. | Las acciones humanas se declaran; no equivalen a pruebas técnicas. |
| metadata-and-naming | 11/11: fechas, zona/DST, decisiones, ExifTool selectivo, nombres recuperables y ensayo local 3.3. | Sin tarea pendiente; alcance de muestras/versiones limitado, alternativa manual conservada y sin equivalencia universal Brute Force. |
| validated-video-compression | 13/13: vídeo real, tiempos/cobertura y recuperación verificados, más revisión visual 3.4 de siete muestras aceptadas. | Sin tarea pendiente; aprobación por lote, límites de fuentes/versiones y pausa para HDR/pistas avanzadas sin política. |
| verified-export-and-delivery | 17/17: exportación/entrega por protocolo, wrapper gphotos y antecedentes seleccionados por alcance/configuración acreditados, historial ilegible, autorizaciones y backup. Ensayo real 2.3 y recuperación del backup verificados. | Sin tarea pendiente; alcance de dos medios sintéticos, evidencia humana diferenciada y límites de API/clientes. Revisar nuevos lotes antes de entregarlos. |

Las cinco propuestas están archivadas y sus requisitos consolidados en
`openspec/specs/`, con el [registro de archivo](archivo-openspec.md). No se han usado
medios personales para el ensayo remoto. El ensayo 2.3 reutiliza datos de
aplicación OAuth existentes en un estado privado y conserva la confirmación de
reproducción del usuario. La configuración de producción y la carpeta de
exportación habitual no se han cambiado; no se ha procesado la biblioteca real.

# Verificación del wrapper gphotos — 2026-12-07

Las cifras automatizadas corresponden a su última ejecución durante el desarrollo
del wrapper. El cierre posterior ejecutó las comprobaciones locales de recuperación
que se detallan aparte; no repitió la suite al cambiar únicamente documentación.

| Comprobación registrada | Resultado y alcance |
| --- | --- |
| Suite rápida completa | 284 pasadas; 92 integraciones deseleccionadas por marcador. Python 3.15.2, pytest 9.2.0 y Pillow 12.3.0 en entorno temporal con el paquete instalado. |
| Integraciones específicas del wrapper | 3 pasadas, sin omisiones: prepare/version con gphotos-uploader-cli 6.0.0 real sin auth; dos recorridos con JPEG/MP4, ExifTool/exportación reales y uploader simulado (cero y fallo). Las 89 integraciones anteriores no se han vuelto a ejecutar. |
| Regresiones nuevas | Alcance/copia exactos, hashes, enlaces, elementos ajenos, IDs repetidos, permisos, perfil vinculado, versión, destino, autenticación fallida, falta de clave, timeout del grupo y bloqueo de estado. Sin secretos en informes. |
| Recorrido integrado | Cero sin recibos pausa; fallo queda incierto. Tras declaración sintética pertinente, backup verificado y reanudación sin segundo envío. No acredita presencia remota ni revisión humana real. |
| Ensayo real | Preparación local de dos derivados auditados con código 0. Auth real completado. Primer push omitió vídeo por filtro vacío; cero mantuvo pausa, usuario/API detectaron el parcial y se completó solo el vídeo. Fechas exactas contrastadas por API; el usuario confirmó después que el vídeo ya se ve. No se le atribuye comprobación explícita de sonido/duración remotos. |
| Fallo y recuperación del backup tras entrega | Fallo PermissionError inyectado antes de copiar: código 3, entrega DELIVERED conservada. Recuperación real: código 0 y 25 archivos verificados con permisos privados; clave fuera del backup. No fue un fallo físico. |
| Reanudación y nueva ejecución | Ambas con código 0 y el mismo job entregado. Se bloqueó cualquier llamada al cliente remoto: habría hecho fallar el ensayo antes de invocarlo. Árbol del uploader sin cambios, sin nuevos envíos durante el cierre. |
| Herramientas/documentación | pip check correcto; cinco especificaciones OpenSpec válidas en modo estricto. Los cinco cambios completados están archivados. |

# Configuración por años — 2026-12-07

La [configuración inicial de producción](configuracion-produccion.md) selecciona
Fotitos/20xx, conserva el año en la exportación habitual y admite 2027 sin editar
la lista. Una prueba con un árbol sintético contrasta los archivos realmente
abiertos por el inventario: excluye raíces que no sean años y mantiene álbumes
anidados válidos.

En `.venv-core`, con el paquete instalado, pasaron **285 pruebas rápidas**;
92 integraciones quedaron deseleccionadas por marcador. Preflight de la copia
local correcto para rutas, reserva de espacio y ExifTool/FFmpeg/ffprobe/HandBrakeCLI.
Se leyeron únicamente nombres de las 27 carpetas raíz, no sus medios.
No se ejecutó el pipeline ni su simulación sobre la biblioteca y no hubo cargas.

[^tests]: [Suite del núcleo](../../tests/).
[^core]: [Núcleo seguro implementado](nucleo-seguro.md).
[^history]: [Regresiones históricas](auditoria-actual.md).
[^scope]: [Alcance y procedencia](alcance.md).
[^pipeline]: [Proceso reanudable implementado](pipeline-reanudable.md).
[^dates]: [Servicio de fechas y ensayo local con las apps](fechas-nombres.md).
[^video]: [Vídeo real y revisión visual con alcance limitado](video-validado.md).
[^export]: [Exportación local y ensayo remoto con alcance limitado](exportacion-entrega.md).
