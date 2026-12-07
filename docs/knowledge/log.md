# Historial del conocimiento

## 2026-12-07

- **Referencia completa de configuración**: Añadido catálogo de 66 entradas aceptadas por el parser, más las doce opciones temporales sobrescribibles por archivo. Cada entrada explica tipo, predeterminado, valor local, efecto y restricciones. Contrastadas todas las claves del TOML local y de los validadores; ejemplos parseados y validados. Enlazado desde README, índice, guía de producción y contrato del manifiesto. Configuración y código sin cambios, sin ejecución sobre medios.

- **Configuración inicial de producción**: El usuario eligió Fotitos/años 2000–2026 y futuras carpetas como 2027. Preparados `media-library.toml` local (0600, ignorado por Git), plantilla versionada y entorno `.venv-core` con ExifTool local en `.tools`. Alcance 20xx, exclusiones previas al inventario, exportación habitual con jerarquía anual, revisión temporal explícita y entrega deshabilitada para la primera fase local.
- **Verificación de configuración**: Preflight correcto y 285 pruebas rápidas pasadas, incluida una nueva regresión que verifica lecturas del inventario en un árbol sintético; 92 integraciones deseleccionadas. Sin inventario de medios, simulación ni aplicación sobre Fotitos; sin cargas remotas. [Uso y políticas](configuracion-produccion.md).

- **Consolidación de OpenSpec**: Las cinco propuestas se han archivado a petición del usuario. Hay cinco especificaciones vigentes, 34 requisitos y 60 escenarios; contenido normativo idéntico al de sus deltas archivados. No quedan cambios activos. Actualizados índices, contexto y enlaces relativos sin modificar código de producción. [Registro de archivo](archivo-openspec.md).

- **Archivo de verified-export-and-delivery**: 17/17 tareas verificadas. Requisitos consolidados sin cambios en `openspec/specs/verified-delivery/spec.md`; artefactos conservados en `openspec/changes/archive/2026-12-07-verified-export-and-delivery/`.

- **Archivo de validated-video-compression**: 13/13 tareas verificadas. Requisitos consolidados sin cambios en `openspec/specs/validated-video/spec.md`; artefactos conservados en `openspec/changes/archive/2026-12-07-validated-video-compression/`.

- **Archivo de metadata-and-naming**: 11/11 tareas verificadas. Requisitos consolidados sin cambios en `openspec/specs/capture-dates-and-names/spec.md`; artefactos conservados en `openspec/changes/archive/2026-12-07-metadata-and-naming/`.

- **Archivo de resumable-pipeline**: 11/11 tareas verificadas. Requisitos consolidados sin cambios en `openspec/specs/guided-pipeline/spec.md`; artefactos conservados en `openspec/changes/archive/2026-12-07-resumable-pipeline/`.

- **Archivo de safe-execution-core**: 15/15 tareas verificadas. Requisitos consolidados sin cambios en `openspec/specs/safe-execution/spec.md`; artefactos conservados en `openspec/changes/archive/2026-12-07-safe-execution-core/`.

- **Cierre de entrega 2.3**: El usuario confirmó «Ok, el vídeo ya se ve en Google Photos». Se registra aceptación de reproducción en contexto, sin atribuir comprobación explícita de sonido/duración remotos; GET ya había acreditado las fechas exactas. El job quedó DELIVERED con evidencia de comando y declaración humana, conservando el envío parcial y la compleción externa del vídeo en el historial.
- **Backup y reanudación del ensayo real**: Fallo inyectado antes de copiar devuelve código 3 y conserva la entrega acreditada. Recuperación con código 0 y 25 archivos respaldados/verificados; clave del almacén fuera del backup. Reanudación y nueva ejecución también con código 0, mismo job e intento. Todas las llamadas al cliente remoto estuvieron bloqueadas durante el cierre y el árbol del uploader permaneció igual: ningún nuevo envío.
- **Estado final de tareas**: Entrega 17/17; las cinco propuestas tienen todas sus tareas verificadas, sin archivar. Conservados hashes del piloto previo y configuración original del uploader. No se procesó la biblioteca real ni se configuró la carpeta de exportación habitual. Límites de filesystem, revisión humana y API conservados. Las últimas cifras automatizadas siguen siendo 284 pruebas rápidas y tres integraciones específicas del wrapper; no se repitieron por este cierre documental. [Evidencia y alcance](ensayo-google-photos.md).

- **Hora y reproducción del ensayo 2.3**: El usuario ve el vídeo, pero todavía no puede reproducirlo. GET de los dos IDs confirma las fechas elegidas al segundo: foto 12:00:00 +01:00 y vídeo 12:00:01 +01:00. El vídeo devuelve READY; no se demuestra un desfase por una interfaz que solo muestra 12:00. Decodificación local completa correcta. Sin nuevos envíos ni cambios de medios; entrega y backup siguen pendientes de la aceptación de reproducción.

- **Avance de entrega 2.3**: Implementado wrapper para gphotos-uploader-cli 6.0.0 con copias verificadas del manifiesto, estado/tokens aislados, perfil vinculado, bloqueo y sin recibos inventados. Conserva el Python del entorno virtual. Corregida la lectura de version en stderr tras comprobar el binario real.
- **Pruebas del wrapper**: 284 pruebas rápidas pasadas, sin omisiones; tres integraciones específicas pasadas: prepare/version con uploader real sin auth y dos pipelines con JPEG/MP4, ExifTool/exportación reales y uploader simulado. Las 89 integraciones anteriores no se han repetido en esta sesión. El timeout termina también al hijo y una reanudación no repite submit tras la declaración/backup.
- **Ensayo real en curso**: Dos medios sintéticos nuevos y sus derivados auditados localmente con código 0, entrega deshabilitada durante preparación. Cuenta/lote autorizados; datos OAuth existentes reutilizados sin modificar la configuración original. Auth completado en estado privado. Primer push con cero entregó solo la imagen: el usuario detectó el vídeo ausente y el inventario lo confirmó. Corregido IncludePatterns vacío (solo imágenes en v6), reproducido en regresión y completado únicamente el vídeo con scope propio. El cliente devuelve los dos medios; revisión final/backup pendientes. Entrega sigue 16/17; ninguna propuesta archivada. [Procedimiento](ensayo-google-photos.md).

- **Cierre de vídeo 3.4**: El usuario aceptó los candidatos complementarios oscuro y de movimiento/textura («Los acepto»). Se conservan las cinco aprobaciones del piloto: siete muestras de biblioteca aceptadas con el mismo perfil RF 22. Revalidados hashes de referencias, candidatos y piloto previo, así como configuraciones congeladas.
- **Estado y límites**: Vídeo 13/13, sin archivar. RF 22 se mantiene como calidad inicial revisada para esas muestras/versiones; no se cambia código/preset ni se activa aprobación automática de otros lotes. Se conservan las diferencias con la captura y el límite de fuentes de 60 FPS generadas, sin acreditar cámara nativa a 60 FPS. Las decisiones son humanas, separadas de la validación técnica.
- **Pendiente**: Entrega 2.3 de adaptador/autenticación y ensayo real con Google Photos. Ninguna cuenta autenticada ni carga remota realizada en este cierre.

## 2026-12-05

- **Preparación de vídeo 3.4**: Reutilizadas cinco aprobaciones del piloto y comprobada la misma huella de perfil RF 22 en siete casos. Dos referencias sintéticas nuevas cubren oscuridad y movimiento/textura; el servicio real genera candidatos técnicamente válidos con instalación/exportación/entrega deshabilitadas. Referencias y piloto previo intactos. Se documentan las diferencias con la captura y los límites de las fuentes de 60 FPS. Las dos decisiones visuales siguen pendientes; vídeo permanece en 12/13, sin archivar ni cambiar código de producción.

- **Ensayo local de metadata 3.3**: Seis muestras sintéticas JPEG/MP4/MOV en invierno/verano, con Europe/Madrid declarado. Attributes conserva contenido codificado y fechas del filesystem esperadas; sus tags difieren de la escritura selectiva del servicio. Rename coincide en doce nombres de ambas ramas, conservando todos los bytes y fechas del filesystem.
- **Photos y procedencia**: El usuario confirmó seis coincidencias de fecha/hora por rama en dos fototecas de prueba. Son declaraciones humanas sobre los valores esperados, sin lectura automática de la interfaz ni medición independiente de su zona. Copias de importación con nombres sin fecha y fechas del filesystem de control en 2001; metadatos embebidos intactos.
- **Cierre y límites**: Metadata 11/11, sin archivar; alternativa manual conservada y sin equivalencia universal Brute Force. Añadidas ficha OKF y matriz agregada sin medios ni rutas personales. Actualizadas referencias de estado; no se cambió código de producción ni se ejecutaron cargas remotas. Vídeo 3.4 y entrega 2.3 conservan sus pendientes.

## 2026-11-15

- **P1 — autoridad de antecedentes**: Reproducidas las tres exclusiones por cabeceras source/archive/target (Z/A/B, derivado reutilizado, contador 1 → 2). La entrega recorre todos los runs y decide por alcance/payload y configuración completa vinculados a las huellas persistidas; una incoherencia solapada pausa antes del cliente. Recuperar cabeceras conserva incertidumbre y autorizaciones consumidas. Doce contratos y cinco integraciones nuevos; 260 pruebas rápidas y 89 integraciones locales pasadas sin omisiones. Entrega 16/17, integración real 2.3 pendiente. Código de vídeo sin cambios; ninguna revisión humana/remota completada ni piloto ejecutado ni propuesta archivada.

- **P1 posterior — truncado de vídeo**: Cuatro regresiones publicaban 1 s de imagen con 2 s de audio en lugar de la fuente de 2 s; una recuperación ready v1 también omitía revalidarse. Se separan duración y cobertura de imagen del audio, con tolerancia de FPS/timestamps y revalidación de pruebas antiguas. Los cuatro candidatos próximos válidos siguen aceptados. Pasados 248 tests rápidos y 15 integraciones A/V reales; vídeo 12/13, sin completar revisión visual 3.4.
- **Cierre de los dos P1 posteriores**: 248 pruebas rápidas y 84 integraciones locales pasadas sin omisiones, con volumen HFS+ sintético y transporte simulado; 12 casos nuevos por grupo. OpenSpec estricto de las cinco propuestas, pip check, OKF y enlaces locales correctos. Ninguna propuesta archivada ni revisión humana/remota completada por inferencia; escritores externos y pérdida física de alimentación siguen sin reproducir.

- **P1 posterior — historial ilegible**: Reproducido el segundo submit de un derivado reutilizado cuando otro manifiesto UNCERTAIN no se podía leer/validar. Entrega exige historial completo y coherente con su journal, conserva diagnóstico y recupera sin enviar otra vez. Cinco contratos y cuatro recorridos locales nuevos; 14 integraciones de entrega, 31 contratos y 241 pruebas rápidas pasados. Entrega 15/16; su tarea remota 2.3 sigue pendiente.

- **Correcciones de revisión integral**: Se reprodujeron y corrigieron los seis hallazgos: bloqueo por identidad del origen, reconciliación de todos los antecedentes del job, propiedad de publicación de rename, autorización por intento, errores de inventario del backup y tiempos relativos A/V con edit lists/padding y silencio medido. Cada corrección incluye regresiones y casos válidos próximos, con commit y push.
- **Evidencia posterior a las correcciones**: 236 pruebas rápidas y 72 integraciones locales pasadas sin omisiones, con temporales/medios sintéticos y cliente remoto simulado. No se atribuye compatibilidad remota ni calidad visual a esos tests. Las ventanas con escritores externos y pérdida física de alimentación siguen sin reproducir.
- **Tareas y límites**: Núcleo 15/15, pipeline 11/11, metadata 10/11 (3.3 humana), vídeo 11/12 (3.4 visual) y exportación/entrega 14/15 (2.3 real de gphotos). README, OKF y contratos reflejan las correcciones; ninguna propuesta archivada ni cuenta/biblioteca personal utilizada.

- **Exportación verificable**: Recetas por identidad/procedencia, fuente original registrada entre ejecuciones, JPEG orientados/ICC, vídeo de carga con codificación y validadores comunes, vigencia, renovación conservando versiones anteriores y auditoría global del alcance.
- **Entrega y recuperación**: Modos local/manual y protocolo CLI con opt-in, snapshot de exportados, recibos diferenciados de comando/declaración, incertidumbre sin reintentos automáticos y backup privado verificado. Transporte remoto probado solo con cliente Python simulado; sin cuentas, credenciales ni cargas reales.
- **Evidencia conjunta**: 206 pruebas rápidas y 61 integraciones locales pasadas sin omisiones, incluidas 16 nuevas con herramientas reales y transporte simulado. Corregidas regresiones CopyN/procedencia y conservación de resoluciones consumidas tras reparar exportados; revisiones humanas siguen bloqueando instalación/exportación. Actualizados README, TOML, contratos y OKF; commits con push tras cada uno.
- **Pendientes de las cinco propuestas**: Núcleo 13/13 y pipeline 11/11; metadata 10/11 (3.3 humana), vídeo 10/11 (3.4 visual), exportación/entrega 11/12 (2.3 adaptador/autenticación real de gphotos). Versión 6.0.0 inspeccionada con configuración temporal vacía, sin auth/push. Ningún cambio archivado.

- **Vídeo implementado y verificable**: Normalización MP4 por remux o recodificación combinada, perfil reproducible, geometría visual con SAR/rotación, PFR/CFR, fechas comunes y validación técnica real. Sustitución con archivo íntegro y publicación exclusiva, pausas/manual, reanudación y limpieza por operación completa.
- **Evidencia de vídeo**: 173 pruebas rápidas y 45 integraciones reales pasadas sin omisiones; 25 nuevas de vídeo con medios sintéticos. Ocho interrupciones entre volumen local y HFS+ sintético, sin recodificar ni perder originales. Wheel con preset incluido comprobado desde fuera del repositorio.
- **Límites comprobados**: Vídeo 10/11 tareas; revisión visual 3.4 pendiente y RF 22 aún propuesto. Metadata 3.3 sigue pendiente; no se afirma equivalencia con Apple Photos Brute Force. AAC de FFmpeg probado; ca_aac de Apple falló en este host. HDR/pistas avanzadas y exportación/entrega conservan sus pendientes. Ningún cambio archivado ni biblioteca personal utilizada; commits con push tras cada uno.

- **Implementación verificable de metadata-and-naming**: CaptureDate, comparación por precisión/offset/zona/DST, decisiones persistentes, lectura y escritura selectiva con ExifTool, renombrados por lote recuperables y validadores reales en metadata. Reutilizados backups, bloqueo, manifiesto y journal; las otras propuestas siguen pendientes, sin archivar cambios.
- **Evidencia real de fechas y nombres**: 139 pruebas rápidas y 20 integraciones pasadas, incluidas 18 nuevas con ExifTool 13.40 y medios sintéticos. Ambas direcciones, contenido/metadatos ajenos, atributos macOS, ciclos, idempotencia e interrupciones; 97 pruebas rápidas previas siguen pasando.
- **Documentación y límite humano**: Añadida ficha de fechas/nombres y actualizados uso, requisitos, contratos y OKF. 10/11 tareas verificadas; 3.3 Attributes/Rename/Apple Photos pendiente con protocolo de ensayo. No se ha usado biblioteca personal ni hecho cargas remotas. Commits pequeños con push tras cada uno.

- **Implementación**: Completado `resumable-pipeline`, sin archivar: comando run, alcance, planificación/aprobación, copias y pausas por ID, validación, reanudación e informes sobre el núcleo existente.
- **Verificación del proceso**: 97 pruebas rápidas pasadas (60 existentes y 37 nuevas), más las 2 integraciones reales del núcleo. Señales reales, EOF/no TTY, fallos de persistencia y recuperación sin repetir productores; recorrido completo con servicios simulados e instalación segura real.
- **Límites de integración**: EXIF, normalización, compresión, exportación y auditoría permanecen sin validador de producción; los adaptadores simulados solo se inyectan en tests. Actualizadas instrucciones y contratos, sin empezar las otras propuestas ni archivar cambios.

- **Implementación**: Completado `safe-execution-core`, sin archivar: paquete, TOML, inventario, contratos, procesos, manifiesto, journal, bloqueo, backups y recuperación por evidencia.
- **Verificación**: 60 pruebas rápidas y 2 integraciones reales con FFmpeg/ffprobe 9.0.2 y HandBrake 1.11.2 sobre fixtures sintéticos; fallos de disco/proceso/persistencia, colisiones e interrupciones cubiertos.
- **Documentación**: Añadida ficha del núcleo y contrato del esquema 1; actualizadas instalación, política y notas de los adaptadores históricos. Commits descriptivos y push a `changes-by-codex` tras cada commit.

## 2026-11-14

- **Planificación**: Añadida la política de tests automatizados solicitada por el usuario e incorporada a las reglas de OpenSpec.

## 2026-11-13

- **Limpieza**: Retirados los archivos fuera del flujo habitual y sus referencias; ajustados alcance, documentación y propuestas de implementación.

- **Verificación**: Cinco propuestas válidas con OpenSpec 2.0.0 en modo estricto; comprobados frontmatter y enlaces locales; scripts conservados sin cambios.
- **Revisión**: Aclarada la independencia del orquestador y la recuperación de una carga cuyo resultado remoto se desconoce.
- **Planificación**: Redactadas cinco propuestas OpenSpec con escenarios y tareas pendientes; añadida guía de agentes y skills evaluadas.
- **Planificación**: Inicializado OpenSpec 2.0.0 sin instalar skills; definido el comando único y cinco entregas dependientes.
- **Creación**: Transcritas las tres capturas; propuestas equivalencias CLI y documentadas las decisiones sobre resolución vertical y FPS.
- **Creación**: Documentados selección/sustitución de vídeos y exportación; completada la lectura de todos los scripts.
- **Creación**: Documentados el flujo manual y la auditoría de nombres y fechas, con tres comprobaciones sintéticas.
- **Creación**: Iniciado el paquete OKF v0.2 con [alcance y procedencia](alcance.md), basado en el commit `bf3554fab9a04414c3f369ecc4a9fc2dcdbb297c`.
