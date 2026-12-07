# Protocolo de entrega configurada v1

El transporte se habilita explícitamente. Un cliente local de confianza debe
limitarse al manifiesto; este protocolo no es una adaptación automática de
un uploader arbitrario. Existe un wrapper optativo para gphotos-uploader-cli
6.0.0, probado localmente y en un ensayo autorizado de dos medios sintéticos.

Ejemplo alternativo de configuración, con un adaptador que implemente el contrato:

```toml
[pipeline.modes]
delivery = "auto"

[delivery]
mode = "configured-cli"
allow_cli = true
target = "alias-no-secreto"
executable = "/ruta/adaptador-con-alcance"
args = ["submit", "{scope}", "{receipts}", "{state}"]
capability_args = ["--capabilities"]
auth_args = ["--auth-check"]
state_dir = "/ruta/estado-uploader"
backup_dir = "/ruta/backup-estado"
require_capture_date = true
```

Las rutas son relativas al TOML o absolutas. State/backup deben ser disjuntos de
source/workspace/archive/export y entre sí. No incluir secretos en argumentos o
TOML. Solo se admiten placeholders scope, receipts, state y job. La lista se pasa
sin shell; no se usa expansión del shell ni se publican stdout/stderr del cliente.

`capability_args` debe devolver por stdout JSON:

```json
{"protocol":"media-library-delivery-v1","scope":"manifest-only","version":"1.0.0","simulated":false}
```

Solo tras acreditar capacidad se ejecuta `auth_args`, que devuelve:

```json
{"authenticated":true,"scope_limited":true,"target":"alias-no-secreto"}
```

Son declaraciones del cliente, no comprobaciones independientes de una cuenta.
El alias debe coincidir con la configuración. Un binario incompatible se rechaza
antes de ejecutar el preflight de autenticación o submit.

`scope.json` contiene protocol, job_id y files. Cada archivo conserva file_id,
identidad lógica, receta, ruta relativa, hash y `path` a la copia aprobada. El
cliente solo puede enviar esos paths tras comprobar sus hashes; no debe recorrer
otras carpetas ni borrar archivos. `source_export` conserva la correspondencia
con el exportado auditado; ninguna ruta del archivo de originales forma parte
del alcance. El wrapper gphotos genera una configuración aislada con copias
verificadas exclusivamente de ese árbol y sin otros jobs.

Si el adaptador proporciona recibos, los escribe en `{receipts}`:

```json
{"protocol":"media-library-delivery-v1","job_id":"id-del-job","receipts":[{"file_id":"id-del-archivo","sha256":"hash-local-completo","remote_id":"identificador-del-cliente"}]}
```

Se exige el conjunto completo, sin duplicados, con job/ID/hash exactos. No incluir
tokens ni campos extra por archivo. El programa registra esos comprobantes como
`client_receipts` y mantiene `remote_presence_verified=false`; no consulta la API.
Sin recibos completos, cero solo acredita el comando y abre pausa de declaración.

La intención SUBMITTING se sincroniza antes de llamar al cliente. Timeout,
interrupción o resultado incierto conserva la pausa y nunca reinicia submit
automáticamente. Revisar el cliente/recibos y declarar delivered o not-delivered;
esta última resolución permite un intento, no reintentos ilimitados.
La declaración explícita genera una autorización ligada al job/intento y se
consume antes de reintentar. Cambiar solo delivery_confirmed no la renueva.
Una resolución antigua sin autorización requiere una nueva declaración explícita.
El alias y la identidad/huella del alcance protegen también entre ejecuciones.
Se reconcilian todos los snapshots del job por intento/revisión, también al
reanudar su propietario antiguo; adoptar un READY no puede ignorar un envío
incierto posterior. Si hay varios jobs solapados con entrega posible, se pausa.
Un historial ilegible o inválido también pausa: ausencia de evidencia legible no
equivale a ausencia de entrega. El diagnóstico conserva ruta/clase de error,
sin contenido del estado. Recuperar acceso o una copia verificada del historial;
un snapshot atrasado requiere recuperar su run desde el journal antes de seguir.
Reanudar después vuelve a reconciliar; no habilita otro submit por sí mismo.

La selección recorre todos los runs del workspace, sin excluirlos por cabeceras
source/archive. `scope.files` y `payload_hash` acreditan el alcance por identidad,
hash y receta. Un alcance disjunto puede excluirse. Si hay solapamiento, se exige
que la configuración efectiva completa coincida con `delivery_signature` del
job antes de usar target para excluir otro destino. Una discrepancia deja pausa
con diagnóstico antes del cliente. El hash abarca todas las opciones, no solo
el alias. Los defaults antiguos sin tabla delivery explícita solo se aceptan si
reproducen esa huella. Esta es evidencia local de configuración, no prueba remota
ni firma contra la edición coordinada del estado.

DELIVERED se persiste antes de respaldar el estado. Un fallo posterior reintenta
el backup y no submit. Las copias privadas verificadas y su recibo se conservan;
si cambian, la ejecución requiere revisión. Los tests de este contrato usan
exclusivamente un script Python local simulado, sin red ni cuentas.

## Wrapper gphotos 6.0.0

El módulo [gphotos_client](../src/media_library/gphotos_client.py) se configura
como `executable="/ruta/python"`. Usar estos argumentos, con el paquete instalado:

```toml
capability_args = ["-m", "media_library.gphotos_client", "--capabilities"]
auth_args = ["-m", "media_library.gphotos_client", "--auth-check", "--state", "{state}", "--scope", "{scope}", "--target", "alias-no-secreto"]
args = ["-m", "media_library.gphotos_client", "submit", "--state", "{state}", "--scope", "{scope}", "--target", "alias-no-secreto"]
```

State contiene un `adapter.json` privado, con exactamente target, account,
client_id, client_secret, album y executable (ruta absoluta del uploader).
El directorio debe ser 0700 y el perfil 0600, propiedad del usuario. Mantener
credenciales fuera de TOML, argumentos, logs y Git. Un binding fija el perfil:
cambiarlo en el mismo estado requiere revisión, no una continuación silenciosa.

`python -m media_library.gphotos_client prepare --state /ruta/estado` comprueba
la versión y prepara una configuración con carpeta vacía, sin autenticar.
Solo con cuenta y lote autorizados, ejecutar `auth --state /ruta/estado` fuera
del pipeline y completar el consentimiento en Google. El backend `file`
mantiene tokens cifrados aislados; guardar su clave por separado. Preflight y
submit necesitan `GPHOTOS_CLI_TOKENSTORE_KEY` heredada del entorno. No poner su
valor literal en el comando o en archivos del repositorio.

Preflight consulta únicamente los álbumes accesibles de la aplicación con
`list albums`; descarta la salida. El correo del perfil no demuestra qué cuenta
se eligió en Google: comprobarla al autenticar y revisar la entrega. Submit
rechaza enlaces, copias cambiadas y elementos ajenos a la carpeta del job, y
ejecuta push con un único SourceFolder y sin borrado.
El job usa `_ALL_FILES_` sobre esa carpeta acreditada: en v6 una lista de
inclusiones vacía selecciona únicamente imágenes y omite los vídeos.

v6.0.0 descarta IDs de carga y continúa tras ciertos errores individuales: no
se generan recibos. Incluso con cero, el pipeline pausa para revisión humana.
Ante fallo/interrupción conserva incertidumbre sin reenvío automático. El backup
privado incluye configuración OAuth y tokens cifrados, no la clave del entorno.
Las [pruebas del wrapper](../tests/test_gphotos_client.py) usan un uploader
simulado para las cargas; una integración comprueba prepare/version con el
binario real, sin autenticar. El [ensayo de cuenta real](knowledge/ensayo-google-photos.md)
es evidencia separada: dos medios sintéticos, fechas exactas por API,
reproducción aceptada y recuperación del backup sin nuevos envíos.
