---
type: Reference
title: Revisión visual del perfil RF 22
description: Siete muestras aceptadas para RF 22, con comprobación técnica, procedencia humana y límites de aplicación.
tags: [actual, video, calidad, ensayo]
status: draft
x_analysis_date: "2026-12-07"
sources:
  - id: evidence
    resource: evidence/revision-rf22-3-4.json
  - id: task
    resource: ../../openspec/changes/archive/2026-12-07-validated-video-compression/tasks.md
  - id: service
    resource: video-validado.md
  - id: screenshot
    resource: herramientas-externas.md
---
# Estado de 3.4

El cambio tiene **13/13 tareas verificadas** y está archivado. Se reutilizaron las
cinco aprobaciones humanas del piloto y se revalidaron las huellas de sus
publicaciones y backups. El 2026-12-07 el usuario aceptó los dos candidatos
sintéticos complementarios («Los acepto»), después de solicitarle comparar
detalle, bloques/bandas, fluidez y sincronía del audio. La tarea 3.4 queda
verificada con **siete muestras de biblioteca aceptadas**. No hubo medición
perceptual independiente ni cambios de código de producción.[^evidence]

Los siete casos comparten la misma huella de perfil: MP4/H.264 x264, RF 22,
preset fast, PFR hasta 30 FPS, píxeles cuadrados y AAC mediante FFmpeg cuando
hay audio. La coincidencia de huella permite reutilizar las aprobaciones
anteriores; no convierte una prueba técnica en aceptación visual.

# Cobertura y procedencia

| Caso | Cobertura | Estado visual |
| --- | --- | --- |
| 05 | Horizontal y reducción a 30 FPS de una fuente de 60 con duplicados | Aceptado en el piloto |
| 06 | Vertical y conservación de 24 FPS | Aceptado en el piloto |
| 07 | MOV con matriz de rotación | Aceptado en el piloto |
| 08 | Vertical sin audio | Aceptado en el piloto |
| 09 | SAR no cuadrado y proporciones | Aceptado en el piloto |
| 10 | Patrón oscuro, rejilla fina y ruido temporal | Aceptado por el usuario el 2026-12-07 |
| 11 | Movimiento, textura y fuente generada a 60 FPS con señal audiovisual | Aceptado por el usuario el 2026-12-07 |

Los dos complementos duran ocho segundos y se generaron a 1920×1080 SDR
progresivo, con referencias H.264 CRF 12. Sus fechas son artificiales y explícitas.
No son tomas nativas de cámara: la fuente 11 se generó directamente a 60 FPS,
con los primeros treinta fotogramas decodificados distintos. La fuente de 60 FPS
del piloto anterior se obtuvo duplicando fotogramas de una toma cercana a 30.
Estas limitaciones se mantienen en la matriz.[^evidence]

El caso 10 tiene luminancia reducida de forma controlada y ruido; se comprobó
su carácter oscuro con signalstats. Esa medición no evalúa calidad perceptual.
El 11 incorpora un cuadro blanco y tonos periódicos para orientar la comparación
de sincronía con su referencia; tampoco sustituyen la validación temporal.

# Comprobación técnica y seguridad

El comando real `run` terminó con código 0 sobre los nuevos fixtures. Ambos
candidatos pasaron las validaciones del servicio: decodificación, geometría,
FPS, fechas, pistas, ahorro, cobertura de imagen y tiempos relativos A/V.
El 10 queda a 1280×720 y 24 FPS sin audio; el 11, a 1280×720 y 30 FPS con una
pista de audio. Su duración de imagen es 8 y 8,033333 segundos respectivamente,
dentro de la tolerancia frente a referencias de 8 segundos.[^evidence]

Instalación, exportación y entrega están deshabilitadas en este nuevo ensayo;
`quality_reviewed` permanece en false. Las referencias, entradas y el piloto
anterior conservan sus hashes, al igual que su historial. Se usan copias
independientes para reproducir los vídeos y no se guardan medios en Git.
El umbral cero se aplica solo al ensayo; el umbral inicial del servicio sigue
siendo 50.000.000 bytes.

# Revisión humana registrada y aplicación a nuevos lotes

La aceptación de los casos 10 y 11 se vincula a sus hashes y a la huella común
del perfil en la matriz. RF 22 se mantiene como calidad inicial revisada para
las muestras y versiones registradas. El valor de configuración y los presets
no se han modificado; `quality_reviewed=false` sigue siendo el valor inicial.

Para nuevos lotes, comparar cada referencia y candidato al mismo tamaño de visualización, con
el mismo reproductor, monitor y brillo. Reproducir principio, mitad y final
y observar también imágenes pausadas:

- 10: detalle en sombras y rejilla, ruido, manchas, bloques y bandas.
- 11: detalle durante movimiento, textura, bordes, fluidez aceptable al limitar
  a 30 FPS y sincronía perceptible del audio frente a la referencia.

Registrar una decisión propia de cada lote y sus hashes. Si alguno se rechaza,
registrar el defecto antes de elegir otra calidad. Las aprobaciones anteriores
de 480p pertenecen a la exportación y se mantienen separadas de esta revisión
del perfil de biblioteca. Una aceptación de muestras tampoco aprueba por sí
sola todos los lotes futuros.[^service]

# Diferencias con la captura

Coinciden MP4, H.264/x264 y el límite de 30 FPS PFR. Se conservan estas diferencias:

- RF 22 es la elección explícita del proyecto; ese valor no aparece en la captura.
- El perfil vertical usa hasta 720×1280 con SAR 1:1; la captura muestra
  405×720 de visualización y almacenamiento anamórfico 1080×720.
- Se utiliza AAC de FFmpeg; la captura indica AAC de CoreAudio.
- Comb Detect/Decomb están desactivados para estas fuentes progresivas;
  la captura los muestra activados.

No se declara identidad con Fast 720p30 ni se cambia el perfil para imitar ajustes
no visibles. La matriz registra versiones, opciones, presets, hashes y la
procedencia de cada aprobación.[^screenshot][^evidence]

[^evidence]: [Matriz de revisión RF 22](evidence/revision-rf22-3-4.json).
[^task]: [Tareas de vídeo](../../openspec/changes/archive/2026-12-07-validated-video-compression/tasks.md).
[^service]: [Servicio y protocolo de vídeo](video-validado.md).
[^screenshot]: [Ajustes visibles de las apps](herramientas-externas.md).
