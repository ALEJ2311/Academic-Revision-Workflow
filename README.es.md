# Academic Revision Workflow

Metodología de revisión de documentos académicos existentes mediante IA, Agent Skills, edición contextualizada, verificación documental y retroalimentación humana.

**Impulsor y mantenedor:** [ALEJ2311](https://github.com/ALEJ2311)

[English](README.md) · [Metodología](docs/methodology.md) · [Caso inicial](case-studies/001-ecuador-legal-research/README.md)

**Estado:** borrador v0.1.0. Incluye una experiencia comunicada por el impulsor del proyecto y un prototipo de verificación, no una validación científica.

## Cómo comenzar

Conserva una copia del original fuera del repositorio público; reúne la rúbrica y las observaciones disponibles. Elige la modalidad preventiva, correctiva o iterativa en `workflows/`. Usa las instrucciones de `skills/` y `prompts/` según la plataforma. Evalúa antes de editar, protege los elementos críticos, revisa una copia, compara el resultado con el original y solicita aprobación de sus autores. Incorpora observaciones del docente cuando existan y vuelve a verificar.

## Auditoría local

Ejecuta `python scripts/compare_documents.py original.docx revisado.docx --output audit.json` con Python 3.10 o superior. Ejecuta las pruebas con `python -m unittest discover -s tests -v`. El informe señala diferencias en características monitorizadas; no certifica la equivalencia semántica, la validez de las fuentes ni la conservación visual.

## Qué aporta

Separa diagnóstico, planificación, edición, auditoría y revisión humana. No pretende ocultar el uso de IA ni garantizar resultados de detectores. El autor conserva el control sobre el trabajo y su responsabilidad académica. Consulta las normas institucionales y las pautas de privacidad.

## Estado y licencia

Los escenarios y la arquitectura multiagente son propuestas; no se afirma que todos se hayan ejecutado en el caso inicial. Licencia pendiente de elección por el mantenedor. Véase `docs/references.md` para las influencias metodológicas.
