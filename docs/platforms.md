# Implementación por plataforma

- Codex: utilizar una carpeta de trabajo con las skills en `.agents/skills/<nombre>/SKILL.md` si la versión instalada admite esa ubicación. Invocar la skill por su nombre o pedir que lea el archivo. Mantener permisos limitados al proyecto.
- Claude Code: consultar la ubicación de skills documentada para la versión instalada (habitualmente `.claude/skills/`).
- ChatGPT / Claude: cargar instrucciones de la skill como referencia cuando no exista instalación nativa para el plan. Adjuntar únicamente documentos autorizados.

No se han probado todas las plataformas. Las capacidades dependen de la versión y del plan; verificar en la documentación vigente. Revisar cualquier skill externa antes de usarla y no ejecutar scripts desconocidos.
