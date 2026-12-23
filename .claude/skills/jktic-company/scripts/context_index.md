<!-- Fuente: Condor jkk_articles id=5a2fb4eb-1ffb-bdd6-964f-6b2590f129b1 | 01 : JKTIC COMPANY GESTOR CONTEXTO INDEX | versión 01 | modificado en Condor 2026-12-22 22:15:51 -->
# JKTIC COMPANY GESTOR CONTEXTO INDEX

Índice de los contextos del gestor de JKTIC: información común que las instrucciones necesitan para completar tareas (datos de la empresa, cuentas, plantillas, búsquedas guardadas, reglas de negocio). Cada contexto es un registro (`jkrg_registers`) de la planilla **01 : 1177 - Contexto Agentes** (`jkrg_templates` id `69be7256-d65a-46ae-8afd-4237a64779e6`).
Para consultar un contexto: `get_entry("jkrg_registers", "{ID}")` y leer su campo `contenido` (`jkrg_fields` con identificador `contenido`).
Cuándo consultarlo: cuando una instrucción lo nombre en su sección `## Contextos requeridos`, o cuando falte un dato y la columna "Cuándo usarlo" coincida.
Otros contextos fuera de esta planilla: relación de módulos nombre en español → nombre técnico (artículo `jkk_articles` id `b5a6fee1-f170-afa7-c27b-6af0b48ffdb8`).
Reglas: un solo tema por contexto, fecha de vigencia si el dato cambia y nunca credenciales ni claves.
Análisis de ambiente de clientes (contextos «Analisis {cliente} {fecha}»): al consultarlos usar siempre el más reciente del cliente; usar todos los del cliente solo si el usuario lo pide.

| N° | Contexto | Descripción | Cuándo usarlo | ID del registro |
|---|---|---|---|---|
| 39546 | Manual de Marca | Logos, colores, tipografía, tono de voz y muestras de JKTIC y Condor Suite | Crear páginas web, correos, presentaciones o piezas con la marca | `888e850f-afe3-47fa-ab4b-8fd3c9d6b875` |
| 39601 | Analisis jktic 2026-12-20 | Análisis del ambiente de jktic del 2026-12-20: documentos controlados, plantillas y registros por estado | Conocer documentos, plantillas y registros de jktic; usar el más reciente | `5aea0f6b-43a2-42c6-a03d-5a6155989aa1` |
