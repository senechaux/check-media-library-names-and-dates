---
type: Reference
title: Archivo de los cinco cambios de OpenSpec
description: Especificaciones vigentes y artefactos históricos tras verificar las 67 tareas del desarrollo.
tags: [actual, openspec, especificaciones, archivo]
status: draft
x_analysis_date: "2026-12-07"
sources:
  - id: specs
    resource: ../../openspec/specs/
  - id: archive
    resource: ../../openspec/changes/archive/
  - id: verification
    resource: verificacion.md
---
# Estado

El 7 de diciembre de 2026 se archivaron las cinco propuestas completadas a petición
del usuario. Las 67 tareas estaban verificadas. Antes de mover cada cambio se
consolidó su especificación principal y se compararon los requisitos y escenarios
con el delta; su contenido se conservó íntegramente.

| Cambio | Tareas | Especificación vigente | Artefactos archivados |
| --- | --- | --- | --- |
| safe-execution-core | 15/15 | [safe-execution](../../openspec/specs/safe-execution/spec.md) | [Propuesta, diseño y tareas](../../openspec/changes/archive/2026-12-07-safe-execution-core/) |
| resumable-pipeline | 11/11 | [guided-pipeline](../../openspec/specs/guided-pipeline/spec.md) | [Propuesta, diseño y tareas](../../openspec/changes/archive/2026-12-07-resumable-pipeline/) |
| metadata-and-naming | 11/11 | [capture-dates-and-names](../../openspec/specs/capture-dates-and-names/spec.md) | [Propuesta, diseño y tareas](../../openspec/changes/archive/2026-12-07-metadata-and-naming/) |
| validated-video-compression | 13/13 | [validated-video](../../openspec/specs/validated-video/spec.md) | [Propuesta, diseño y tareas](../../openspec/changes/archive/2026-12-07-validated-video-compression/) |
| verified-export-and-delivery | 17/17 | [verified-delivery](../../openspec/specs/verified-delivery/spec.md) | [Propuesta, diseño y tareas](../../openspec/changes/archive/2026-12-07-verified-export-and-delivery/) |

Las especificaciones principales contienen 34 requisitos y 60 escenarios. Se
añadió un Purpose descriptivo a cada delta antes de sincronizarlo; no quedaron
propósitos TBD ni encabezados de operaciones ADDED/MODIFIED en las principales.
Cada cambio conservó su `.openspec.yaml` y sus cinco archivos. Los enlaces relativos a documentación se ajustaron al nuevo nivel del archivo. Hay un commit
independiente por cambio, con push después de cada commit.

# Uso posterior

`openspec/specs/` describe los contratos vigentes. Los cambios nuevos se preparan
en `openspec/changes/`; el contenido de `archive/` es el historial que fundamenta
las decisiones, las comprobaciones y sus límites.

El archivo no ejecuta el programa, modifica medios ni activa entregas remotas.
Las limitaciones documentadas de formatos, filesystem, zona horaria, revisión
humana y Google Photos siguen siendo aplicables. La [verificación](verificacion.md)
distingue pruebas automatizadas, ensayos reales y declaraciones humanas.
