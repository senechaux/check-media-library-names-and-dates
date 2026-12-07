---
type: Reference
title: Alcance y procedencia
description: Cómo interpretar esta documentación y distinguir observaciones de propuestas.
tags: [proyecto, documentacion, okf]
status: draft
x_snapshot_commit: bf3554fab9a04414c3f369ecc4a9fc2dcdbb297c
x_analysis_date: "2026-11-13"
sources:
  - id: repository
    resource: https://github.com/senechaux/check-media-library-names-and-dates/tree/bf3554fab9a04414c3f369ecc4a9fc2dcdbb297c
    title: Código y README analizados
  - id: okf
    resource: https://github.com/GoogleCloudPlatform/open-knowledge-format/blob/main/SPEC.md
    title: Especificación OKF v0.2 consultada el 2026-11-13
---
# Alcance

Desde el 2026-11-15, el [núcleo seguro](nucleo-seguro.md) y sus pruebas añaden
comportamiento implementado a la instantánea histórica. Las fichas de scripts
conservan su procedencia del commit original e indican los adaptadores modificados.
El núcleo está implementado, verificado y archivado;
`resumable-pipeline` también está implementado. La etapa de
[fechas y nombres](fechas-nombres.md) ya usa ExifTool y validadores reales;
`metadata-and-naming` tiene 11/11 tareas verificadas, con el
[ensayo local de apps](ensayo-apps.md) documentado y alternativa manual conservada.
[Vídeo validado](video-validado.md) integra normalización y compresión reales,
con revisión visual 3.4 documentada sobre siete muestras aceptadas. [Exportación y entrega](exportacion-entrega.md)
implementa recetas, derivados y auditoría reales, más protocolo de entrega y backup
probados con transporte simulado. Incluye wrapper gphotos y
[ensayo real 2.3](ensayo-google-photos.md) verificado sobre dos medios sintéticos:
autenticación, fechas por API, reproducción aceptada y recuperación del backup.
Entrega tiene 17/17 tareas, con el envío parcial y su corrección conservados en
la evidencia. Los cinco cambios están [archivados](archivo-openspec.md), con
especificaciones vigentes consolidadas. No se ha ejecutado el flujo nuevo sobre
la biblioteca personal.

Este paquete documenta los seis archivos Python que siguen en uso, tomando como
referencia el commit indicado. El código tiene prioridad sobre el README cuando difieren.
El objetivo del proyecto es ordenar una biblioteca local de fotos y vídeos,
detectar problemas de nombres y fechas y preparar copias para Google Photos.[^repository]

El análisis combina lectura de todas las funciones y seguimiento de las llamadas
desde cada `main()`. Las comprobaciones sintéticas se identifican expresamente.
No se ha ejecutado el proceso sobre la biblioteca personal, ni se ha comprobado
la sincronización con Dropbox, Google Drive, Apple Photos o Google Photos.

# Convenciones

- **Actual**: comportamiento que se observa en el código de referencia.
- **Hallazgo**: defecto o limitación, con evidencia y efecto concreto.
- **Propuesto**: decisión de diseño pendiente de implementar y revisar.
- **Pendiente de comprobar**: una captura o el código no permiten demostrarlo.

Los conceptos usan Markdown UTF-8 con frontmatter YAML y enlaces ordinarios.
`index.md` identifica la versión del paquete; `log.md` conserva su historial.
Se omite `verified`: una revisión del agente no equivale a una aprobación humana.
Los documentos permanecen en `draft` hasta su revisión.[^okf]

Las fuentes del código apuntan al commit completo para conservar su procedencia
aunque los scripts cambien. Los enlaces relativos entre conceptos permiten
copiar `docs/knowledge/` como paquete independiente. Las fuentes web con `main`
o `latest` reflejan la consulta indicada y pueden cambiar posteriormente.

Las tres capturas del usuario se transcriben en la documentación de planificación.
No se guardan imágenes de la biblioteca ni se inventa una ruta a los adjuntos.

# Mantenimiento

Al implementar una capacidad, actualizar la documentación del comportamiento
actual y su referencia al código. Las especificaciones vigentes viven en
`openspec/specs/`; las propuestas futuras, en `openspec/changes/`, y su historial
completado, en `openspec/changes/archive/`. Al cerrar un cambio, sincronizar sus
requisitos implementados y verificados antes de archivarlo.

[^repository]: [Repositorio en el commit analizado](https://github.com/senechaux/check-media-library-names-and-dates/tree/bf3554fab9a04414c3f369ecc4a9fc2dcdbb297c).
[^okf]: [Open Knowledge Format v0.2](https://github.com/GoogleCloudPlatform/open-knowledge-format/blob/main/SPEC.md).
