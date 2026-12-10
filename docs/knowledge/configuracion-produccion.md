---
type: Playbook
title: Configuración inicial de producción
description: Alcance por años, destinos y herramientas preparados para una primera simulación local sobre Fotitos.
tags: [actual, configuracion, produccion, alcance]
status: draft
x_analysis_date: "2026-12-07"
sources:
  - id: template
    resource: ../../media-library.production.example.toml
  - id: scope-test
    resource: ../../tests/test_production_scope.py
  - id: configuration
    resource: ../../src/media_library/config.py
  - id: inventory
    resource: ../../src/media_library/inventory.py
  - id: pipeline
    resource: pipeline-reanudable.md
---
# Configuración preparada

La [referencia completa de opciones TOML](referencia-configuracion-toml.md)
explica una a una las claves presentes y las opcionales. Esta guía resume la
configuración elegida para Fotitos y cómo preparar su primera simulación.

El usuario eligió únicamente las carpetas de Fotitos cuyo nombre es un año,
actualmente de 2000 a 2026, con incorporación automática de 2027.

La copia operativa es `media-library.toml` en la raíz del proyecto. Es local,
tiene permisos 0600 y está excluida de Git. La [plantilla versionada](../../media-library.production.example.toml)
contiene las mismas políticas, con el nombre de la carpeta de Insync sustituido
por `tu-cuenta`. No contiene credenciales.

| Uso | Ruta configurada |
| --- | --- |
| Origen | Carpeta Fotitos de la cuenta de Insync existente. |
| Trabajo, manifiestos y journal | `~/Library/Application Support/media-library-manager/workspace` |
| Backups de los medios originales | `~/Fotitos_media_library_archive` |
| Derivados preparados para subir | `~/Fotitos_compressed_to_upload_to_gphotos` |

Los cuatro destinos son disjuntos. Mantener el origen en Fotitos, en lugar de
un año concreto, conserva la jerarquía: `2026/álbum/foto.jpg` se exporta como
`Fotitos_compressed_to_upload_to_gphotos/2026/álbum/foto.jpg`.

# Alcance y políticas

`pipeline.include = ["20[0-9][0-9]/*"]` selecciona los archivos bajo carpetas
raíz 2000–2099. Incluye 2027 cuando exista y no requiere una lista anual fija.
Los álbumes y subcarpetas interiores se conservan aunque sus nombres no sean años.

El inventario se ejecuta antes de esa selección. Por eso se incluyen también
exclusiones que podan los nombres raíz que no sean exactamente 20xx, además de
`.DS_Store` y `.localized`. No se recorre Camera Uploads ni una carpeta como
`2026 pendiente`. Una regresión con árbol sintético verifica las lecturas reales
del inventario, las exclusiones y la inclusión del año futuro.

Las etapas de metadata, normalización, compresión, instalación, exportación y
auditoría están en auto. Se conservan estas decisiones explícitas:

- Revisión inicial de importación manual.
- Fechas con política review, sin imponer una zona global a toda la biblioteca
  ni asumir la semántica QuickTime. Los conflictos piden una decisión.
- Sin ajustes implícitos de fechas de creación/modificación del filesystem.
- Vídeos desde 50.000.000 bytes: perfil archive-720p30, RF 22, PFR hasta 30 FPS.
  Los nuevos candidatos requieren revisión antes de sustituir originales.
- Exportación JPEG hasta 1200 px y vídeo upload-480p30; las nuevas recodificaciones
  de carga también requieren revisión.
- Entrega disabled: esta primera configuración termina en el alcance local.
  No contiene un perfil OAuth de producción ni inicia el uploader global.

La carpeta habitual de exportación ya existe y tiene 27 carpetas de años. Los
derivados heredados que no tengan evidencia de esta aplicación pueden producir
conflictos: el programa no los adopta ni sobrescribe automáticamente. La
simulación permite revisar ese caso antes de aplicar cambios.

# Entorno y primera ejecución

El paquete, Pillow y pytest están instalados en `.venv-core`. ExifTool 13.40
se conserva en `.tools/exiftool-13.40`, copiado de la distribución pública usada
en el ensayo. Ambos directorios están excluidos de Git. La configuración fija
las rutas ya instaladas de FFmpeg, ffprobe y HandBrakeCLI.

Se validan estructura, rutas, permisos, espacio y herramientas mediante preflight,
sin inventariar medios ni ejecutar el pipeline real. La evidencia local queda en
`.media-library/production-config-preflight.json`. Este archivo tampoco se versiona.
El preflight pasó con las cuatro herramientas y reconoció las 27 carpetas de
años existentes. La suite rápida pasó en el entorno permanente: 285 pruebas,
incluida la regresión del alcance; las 92 integraciones no se repitieron.

Desde la raíz del proyecto, el siguiente comando prepara la simulación:

```bash
.venv-core/bin/python -m media_library run --config media-library.toml --dry-run
```

No se ha ejecutado ese comando sobre la biblioteca durante la preparación.
La simulación sí leerá e inventariará los medios del alcance y escribirá plan,
manifiesto e informes en el workspace; no cambia medios ni realiza cargas.
Revisar el informe antes de pasar a una aplicación. Las pausas conservarán
sus decisiones y mostrarán la orden de reanudación correspondiente.
