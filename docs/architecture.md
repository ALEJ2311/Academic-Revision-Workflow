# Arquitectura propuesta

Un orquestador mantiene el inventario, plan y registro de decisiones. Roles lógicos: editor lingüístico, revisor académico, auditor de integridad y revisor documental. Los revisores no modifican concurrentemente el mismo archivo; el orquestador integra propuestas y vuelve a ejecutar controles. El autor aprueba los cambios sustantivos y la versión final.

Puede ejecutarse con un agente de forma secuencial o con subagentes cuando la plataforma lo permita. No se presume independencia estadística por utilizar múltiples agentes del mismo modelo. El criterio humano especializado no se reemplaza con un agente.

Interfaces: diagnóstico Markdown, plan Markdown, DOCX de trabajo, registro de cambios Markdown, auditoría JSON y revisión humana Markdown. Las rutas de archivos privados permanecen fuera del repositorio público.
