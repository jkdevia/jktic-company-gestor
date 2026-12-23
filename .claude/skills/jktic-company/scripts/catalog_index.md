<!-- Fuente: Condor jkk_articles id=db9d1f2b-0538-a162-c809-6af12d4b9cae | 01 : JKTIC COMPANY GESTOR CATALOGO INDEX | versión 01 | modificado en Condor 2026-12-20 16:14:12 -->
# JKTIC COMPANY GESTOR CATALOGO INDEX

Índice de las instrucciones del gestor de JKTIC. Cada instrucción es un registro (`jkrg_registers`) de la planilla **01 : 1159 - Instrucciones Agentes** (`jkrg_templates` id `94a5f4cf-7bcb-a726-4b98-6af0b16de716`).
Para consultar una instrucción: `get_entry("jkrg_registers", "<ID>")` y leer su campo `contenido` (`jkrg_fields` con identificador `contenido`).

| N° | Instrucción | Descripción | ID del registro |
|---|---|---|---|
| 38356 | Revisar recibos de caja | Abre la búsqueda guardada AFN-FOR-0461 - Recibo de Pago Clientes, toma del primer recibo el valor pagado y la cuenta bancaria, abre el extracto de esa cuenta en AFN - Extractos, valida en su PDF el pago (fecha, valor y NIT) y, si se valida, aprueba el recibo y cierra las pestañas. | `302c3f56-e82f-4aa9-81e7-2ebfc444e35f` |
| 38358 | Cerrar reuniones | Va al Inicio, entra a **Actividades → Reuniones** en el menú lateral y filtra las reuniones en estado **No realizada**. | `ea658546-7f85-45b9-a2a5-fb05f780f9fb` |
| 38382 | Crear una propuesta | Va al Home de Cóndor, da clic en el menú **Herramientas**, informa las opciones disponibles y espera indicaciones para continuar con la propuesta. | `c8c478ed-5d31-4423-9560-3b92bc2e1146` |
| 38487 | Crear carta de aceptación | Desde un cliente potencial crea la solicitud de cotización (VEN-FOR-0331), convierte el lead en cuenta y oportunidad, crea la propuesta Agente Empresarial (VEN-FOR-0484), deja listo el correo de la propuesta sin enviarlo y crea la carta de aceptación (VEN-FOR-0161). | `1bc823e9-3be7-4aae-9f5e-c7431ea0a7d4` |
| 38488 | Instrucción de prueba | Instrucción creada para verificar el funcionamiento del gestor de JKTIC. | `0ec29a03-574b-4b4c-a1cc-92c8f9feb1b4` |
| 38520 | Abrir plantilla 1160 - 2026 - Interés | Va a **Registros → Plantillas**, busca la plantilla **01 : 1160 - 2026 - Interés**, la abre e informa sus datos, campos y registros recientes. | `6c79262e-d955-4196-a80b-43a19160f601` |
| 38544 | Generar historias de usuario de un consolidado | Abre el consolidado GPR-FOR-0412 por su N°, valida que tenga al menos una firma realizada, identifica proyecto y fase, compara con las historias ya vinculadas a la fase y crea solo las faltantes en el formulario fijo GPR-FOR-0411 con estado 01 - Nueva. | `a0594c28-7760-4cb9-a64b-fb6d6ab194f7` |
| 38627 | Enviar correo de cierre de solicitud | Recibido el N° de registro, lo ejecuta directo sin pedir aprobación: abre su detalle, toma el CORREO RADICADO (todas las direcciones), redacta el correo desde Actividades con la plantilla SPV - Cierre solicitud de servicio y el remitente por defecto, lo envía y confirma en el Historial que quedó Enviado. | `3864cc30-605c-4834-9a49-c70970b0908c` |
| 39259 | Cerrar solicitud | Recibido el N° de registro, lo ejecuta directo sin pedir aprobación: edita el registro, cambia el Estado a Cerrado, guarda, verifica la fecha de cierre y luego ejecuta la instrucción 38627 para enviar el correo de cierre. | `bb0ca54f-6edc-4ffe-83ba-16c6384994ef` |
| 39558 | Análisis de Ambiente Cliente | Analiza por SOAP documentos controlados, plantillas y registros de un cliente. | `b54b176a-32f5-4cd1-92a4-283b0da1ac21` |
