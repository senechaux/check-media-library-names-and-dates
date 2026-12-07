---
type: Playbook
title: Ensayo de entrega a Google Photos
description: Adaptador limitado al manifiesto, ensayo remoto sintético y recuperación del backup verificados.
tags: [actual, entrega, pruebas, google-photos]
status: draft
x_analysis_date: "2026-12-07"
sources:
  - id: adapter
    resource: ../../src/media_library/gphotos_client.py
  - id: tests
    resource: ../../tests/test_gphotos_client.py
  - id: protocol
    resource: ../delivery-protocol.md
  - id: task
    resource: ../../openspec/changes/archive/2026-12-07-verified-export-and-delivery/tasks.md
  - id: api
    resource: https://developers.google.com/photos/support/updates
  - id: oauth
    resource: https://developers.google.com/photos/overview/configure-your-app
  - id: client
    resource: https://github.com/gphotosuploader/gphotos-uploader-cli/blob/v6.0.0/internal/cli/push/push.go
  - id: filter
    resource: https://github.com/gphotosuploader/gphotos-uploader-cli/blob/v6.0.0/internal/filter/filter.go
  - id: evidence
    resource: evidence/ensayo-google-photos-2-3.json
  - id: media-metadata
    resource: https://developers.google.com/photos/library/reference/rest/v1/mediaItems
---
# Estado

La tarea 2.3 está verificada con alcance limitado: adaptador implementado y probado;
cuenta y lote sintético autorizados por el usuario. Reutilizados los datos de
aplicación OAuth existentes, sin modificar la configuración original. Auth
completado con estado aislado. El primer envío omitió el vídeo por un error de
filtro del wrapper, detectado por el usuario y corregido. Una operación de
compleción envió solo el vídeo pendiente. El cliente devuelve los dos medios,
la API confirma sus fechas exactas y el usuario confirmó que el vídeo ya se ve.
Backup y recuperación verificados, sin nuevos envíos durante el cierre. Las pruebas automatizadas de carga usan exclusivamente
un ejecutable simulado; una integración adicional ejecuta prepare/version con
el uploader real, sin autenticar ni enviar.[^task][^tests]
La [evidencia agregada](evidence/ensayo-google-photos-2-3.json) distingue el primer
envío parcial, la compleción del vídeo, la confirmación humana y el cierre, sin credenciales.

El ensayo local está preparado en la subcarpeta
`ensayo-google-photos-2-3-20261207` de la carpeta de pruebas de Downloads.
Contiene una imagen sintética 640×360 y un vídeo sintético 320×180, 24 FPS,
dos segundos y audio de prueba. No contiene fotos personales. El TOML
`preparacion-local.toml` mantiene entrega deshabilitada. Su ejecución
`6572dfe8a63c4c459d6dd0ac4f7bc8d5` terminó con código 0, dos derivados auditados y
sin pendientes. `evidencia` conserva configuración, huellas y resultado local.
El perfil operativo ya está preparado en el estado privado; la plantilla no
contiene credenciales. La clave generada se conserva en `secreto-local` (0700,
archivo 0600), fuera del estado y de su backup. El álbum autorizado es
`media-library-manager-test-2-3-20261207`.

# Contrato del adaptador

`python -m media_library.gphotos_client` implementa el protocolo v1. Solo admite
gphotos-uploader-cli 6.0.0, verificado por su comando version. No instala ni
actualiza el uploader, y nunca usa su configuración global.[^adapter]

El archivo privado `state/adapter.json` identifica alias target, cuenta declarada,
client_id, client_secret, álbum y ruta absoluta del ejecutable. Se exige propiedad
del usuario y permisos privados; el directorio state debe ser 0700 y el perfil
0600. No añadir el perfil a Git, argumentos, TOML o informes.
Al preparar el estado se fija la huella del perfil privado en `binding.json`.
Cambiar cuenta, aplicación, álbum o credenciales conservando el mismo estado
produce rechazo. Reconfigurar requiere un estado/alias nuevo y revisar las
entregas anteriores; no borrar el binding para continuar un job incierto.
Esta huella local no protege contra edición coordinada del estado.

Cada ejecución genera JSON válido como `state/uploader/config.hjson`, con un solo
job y `DeleteAfterUpload=false`. El SourceFolder contiene copias de los archivos
de scope.json, identificadas por file_id y extensión. Se comprueban hashes y se
rechazan enlaces, rutas fuera del alcance, IDs repetidos, contenido ajeno y copias
modificadas. Un bloqueo protege el estado del adaptador entre procesos locales.
El uploader hereda el grupo del wrapper para que el timeout del pipeline termine
ambos procesos. No coordina clientes externos ni elimina las carreras ya
documentadas con escritores ajenos.[^adapter][^tests]

La autenticación es un paso explícito fuera del pipeline. `prepare` configura un
job vacío sin red y `auth` inicia el flujo interactivo del uploader. El backend
es `file`, cifrado y privado por estado, para evitar sobrescribir tokens del
llavero global. Los comandos no interactivos requieren la clave mediante
`GPHOTOS_CLI_TOKENSTORE_KEY`, heredada del entorno. No escribir el valor literal
en comandos, historial o archivos del repositorio. Conservar la clave por separado
en un gestor de contraseñas: un backup de tokens cifrados no la recupera.

`--auth-check` comprueba versión, perfil y copias del alcance, y ejecuta
`list albums` para comprobar acceso con el token. Esta lectura puede consultar
álbumes accesibles creados por la aplicación; no sube ni borra medios. Su salida
se descarta. La cuenta del perfil es una etiqueta: el cliente no acredita que el
usuario seleccionado en Google coincida con ese correo. Verificarlo durante el
consentimiento y en la revisión remota.

`submit` invoca una sola vez push sobre esa configuración. v6.0.0 descarta el ID
devuelto por la carga y continúa tras algunos errores por archivo; por tanto,
cero solo significa que terminó el comando. No se generan recibos por archivo.
El pipeline pausa para revisión humana; mantiene `remote_presence_verified=false`
y conserva sus reglas de incertidumbre y autorización de un solo uso.[^client][^protocol]

# Incidencias del ensayo real

La primera preparación rechazó version porque el binario real escribe ese dato
en stderr. Corregido y añadido un ensayo local con el uploader instalado que
no autentica ni sube.

El primer submit del pipeline terminó con cero, pero solo entregó la imagen.
El usuario señaló que faltaba el vídeo y el inventario del álbum confirmó un
elemento. El wrapper había generado `IncludePatterns=[]`: en v6.0.0 el filtro
vacío usa exclusivamente extensiones de imagen.[^filter] Se corrigió a `_ALL_FILES_`;
la carpeta física continúa limitada a las copias verificadas del scope.
La regresión con JPEG y MP4 falló antes de corregirlo; ahora comprueba ambos
archivos enviados, y la integración del pipeline también incluye ambos formatos.

Para completar el ensayo se comprobó otra vez la ausencia del vídeo, se preparó
un scope de un solo archivo y se ejecutó una única compleción externa al run.
La imagen no estaba en esa carpeta ni se reenvió. No se modificaron manifiesto
ni journal para ocultar el envío parcial. El cliente devuelve ahora exactamente
los dos nombres previstos, cuyos IDs se conservan solo en evidencia privada.
El run original permaneció COMMAND_SUCCEEDED, sin confirmar, durante la revisión humana.
Su contador de un intento no incluye la compleción externa de un vídeo: fueron
dos comandos de envío sobre alcances distintos. Una reanudación sin declaración
permaneció en pausa y no modificó el estado del uploader.

## Comprobación de hora y procesamiento

El usuario informó que el vídeo ya aparecía, pero no podía reproducirse, y que
la interfaz mostraba «7 dic Hoy a las 12:00 GMT+01:00». Esa representación solo
permite comparar hasta el minuto. Una consulta GET de metadatos de los dos IDs
del ensayo confirmó las fechas exactas:

| Medio | creationTime de la API | Europe/Madrid | Resultado |
| --- | --- | --- | --- |
| Imagen | 2026-12-07T11:00:00Z | 2026-12-07 12:00:00 +01:00 | Coincide con la fecha elegida. |
| Vídeo | 2026-12-07T11:00:01Z | 2026-12-07 12:00:01 +01:00 | Coincide, incluido el segundo. |

El vídeo devolvió estado READY, 320×180 y 24 FPS. Google distingue PROCESSING
(visible pero todavía no reproducible), READY y FAILED.[^media-metadata]
En esta consulta ya estaba READY; no se atribuye el problema observado a un
estado PROCESSING que no se ha medido. El archivo local también se decodificó
completo con FFmpeg sin errores. Tras solicitar actualizar y volver a abrir el
vídeo, el usuario confirmó: «Ok, el vídeo ya se ve en Google Photos». Se registra
como aceptación de reproducción en ese contexto; no se le atribuye una
comprobación explícita de sonido o duración remotos.

La consulta solo leyó metadatos de esos dos medios, sin nuevas cargas ni cambios
de fecha. La credencial se usó en memoria desde el almacén cifrado privado; no se
incluye en la evidencia. Esta observación API no verifica los bytes remotos ni
la reproducción humana y no modificó por sí sola las declaraciones del pipeline:
el job continuó COMMAND_SUCCEEDED hasta registrar la confirmación posterior.

# Cierre y recuperación verificados

La confirmación se registró sobre el run `dbea978b9f464e5aa6e5c3268e79c73f`.
El job pasó a DELIVERED con `command_and_human_declaration`; conserva
`remote_presence_verified=false`, pues no se acredita equivalencia de bytes
remotos ni una revisión perceptual universal.

| Comprobación | Resultado |
| --- | --- |
| Backup no disponible, fallo inyectado antes de copiar | Código 3; entrega DELIVERED conservada y backup pendiente. No fue un fallo físico. |
| Recuperar el backup al reanudar | Código 0; 25 archivos respaldados y verificados, permisos privados y clave del almacén fuera del backup. |
| Reanudar una ejecución completada | Código 0; mismo job e intento, sin cambios en el árbol del uploader. |
| Nueva ejecución local con el mismo alcance | Código 0; adopta el job entregado, sin nuevo submit. Run `b1d0c6a363ed4ccdaccd521f265c8d61`. |

Durante estas cuatro comprobaciones se bloqueó cualquier llamada al cliente
remoto: un intento de invocarlo habría hecho fallar la comprobación antes de
ejecutarlo. El cierre no realizó más envíos. El job original mantiene un intento;
la compleción externa anterior del vídeo sigue documentada por separado.
Se conservaron los hashes de los medios del piloto previo y la configuración
original del uploader. No se ejecutó el flujo sobre la biblioteca personal ni
se configuró todavía su carpeta de exportación habitual.

El resultado cierra 2.3 (17/17 tareas); la propuesta está archivada. Interrupción
de red real, escritores ajenos y pérdida física de alimentación no se ensayaron
durante la entrega; las pruebas simuladas y los límites documentados conservan
su alcance. Tampoco se verificó toda la biblioteca remota.

# Configuración posterior a la autorización

Con el paquete instalado, configurar Python como ejecutable y el módulo como
argumentos. Este ejemplo describe un perfil ya autorizado; no es la configuración
activa del ensayo:

```toml
[pipeline.modes]
delivery = "auto"

[delivery]
mode = "configured-cli"
allow_cli = true
target = "google-photos-test-2-3"
executable = "/ruta/entorno/bin/python"
capability_args = ["-m", "media_library.gphotos_client", "--capabilities"]
auth_args = ["-m", "media_library.gphotos_client", "--auth-check", "--state", "{state}", "--scope", "{scope}", "--target", "google-photos-test-2-3"]
args = ["-m", "media_library.gphotos_client", "submit", "--state", "{state}", "--scope", "{scope}", "--target", "google-photos-test-2-3"]
state_dir = "estado-uploader"
backup_dir = "backup-estado-uploader"
require_capture_date = true
```

State/backup deben ser disjuntos del origen, exportación, workspace y archivo.
El backup privado contiene también la configuración OAuth y el estado del
uploader: tratarlo como información confidencial, sin copiarlo al repositorio.

# Protocolo del ensayo y futuras repeticiones

1. Cuenta y lote autorizados: únicamente los dos derivados sintéticos y el
   álbum propuesto. Revisar esos archivos antes de subirlos.
2. Perfil privado preparado reutilizando la aplicación OAuth existente. En una
   instalación nueva, elegir un proyecto propio con Photos Library API habilitada
   y cliente de escritorio. No pegar secretos en el chat. Google exige OAuth
   de usuario, no cuentas de servicio.[^oauth]
3. Preparar estado vacío y realizar auth con el usuario presente. Revisar la
   cuenta elegida y los scopes solicitados: appendonly, readonly.appcreateddata
   y edit.appcreateddata. La lectura queda limitada a datos de la app; no permite
   auditar toda la biblioteca personal.[^api]
4. Guardar un TOML de entrega separado, planificar y aprobar su alcance. Registrar
   hashes de derivados y job antes de submit. Observar el resultado real y
   comprobar álbum, dos medios, orientación, fecha y reproducción en Google Photos.
   Declarar entrega únicamente tras comprobar el conjunto completo; un resultado
   parcial o incierto se reconcilia, sin repetir todo el lote automáticamente.
5. Verificar backup de estado y reanudar sin otro submit. Contrastar antes/después
   del álbum y del estado. No provocar una segunda carga para probar interrupción:
   cubrir primero la ventana después de submit con evidencia suficiente para
   reconciliar; cualquier nueva interacción remota debe conservar el alcance
   autorizado. Registrar qué se observó y qué solo se simuló.

En futuras repeticiones, no declarar cierre mientras falten esas comprobaciones.
Una declaración humana acredita la revisión declarada, sin convertirla en recibo
API ni en verificación remota independiente.[^task][^protocol]

[^adapter]: [Adaptador gphotos](../../src/media_library/gphotos_client.py).
[^tests]: [Pruebas del wrapper con transporte simulado](../../tests/test_gphotos_client.py).
[^protocol]: [Protocolo de entrega y recuperación](../delivery-protocol.md).
[^task]: [Tareas de verified-export-and-delivery](../../openspec/changes/archive/2026-12-07-verified-export-and-delivery/tasks.md).
[^api]: [Cambios oficiales de Photos API](https://developers.google.com/photos/support/updates).
[^oauth]: [Configuración oficial de la aplicación](https://developers.google.com/photos/overview/configure-your-app).
[^client]: [Implementación de push v6.0.0](https://github.com/gphotosuploader/gphotos-uploader-cli/blob/v6.0.0/internal/cli/push/push.go).
[^filter]: [Filtro real v6.0.0 y su valor por defecto](https://github.com/gphotosuploader/gphotos-uploader-cli/blob/v6.0.0/internal/filter/filter.go).
[^media-metadata]: [MediaMetadata y estados de procesamiento oficiales](https://developers.google.com/photos/library/reference/rest/v1/mediaItems).
