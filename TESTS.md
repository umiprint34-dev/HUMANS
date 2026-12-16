# Verificación 0.3 alpha

Ejecutado: `node --check site/app.js` (correcto). Chromium/Playwright con HTML ensamblado en memoria: inicio, selección de afinidades, exportación SVG, exportación PNG, aviso de backend sin configurar, activación/desactivación del audio, ancho móvil, ausencia de excepciones JavaScript no capturadas (8 comprobaciones correctas). El navegador del entorno bloquea navegación HTTP/file; por ello no se comprobó la navegación real de enlaces ni la aplicación de headers HTTP en esta sesión. No se ejecutó SQL en PostgreSQL ni Supabase. El test incluido usa HTML en memoria y no simula datos del servidor.

## Pruebas obligatorias antes de abrir registros
- Crear A, B y C; confirmar sus correos; probar recuperación y expiración de sesión.
- Guardar perfil y portada; verificar que un perfil oculto no aparece en Explorar.
- A envía solicitud a B, B acepta, ambos conversan desde navegadores independientes y recargan. C no puede leer ni enviar mensajes de A/B usando API directa. Probar solicitudes rechazadas.
- A bloquea B; comprobar que desaparece de exploración y chat y que RPC rechaza lectura y escritura. Verificar que las portadas públicas siguen siendo públicas por enlace (limitación explícita).
- Denunciar; comprobar que la fila es accesible al operador y no a otros usuarios. Probar contenido HTML malicioso como texto.
- Probar borrado de cuenta con imagen y sin imagen, verificar que se eliminan los objetos y datos asociados.
- Comprobar políticas RLS con llamadas directas, permisos de roles, archivos, límites y concurrencia. Realizar auditoría de abuso y carga; definir plan de moderación y backups.
- Probar navegación, descargas, sonido, accesibilidad y móvil bajo HTTPS desplegado.

No declarar producción hasta superar todas estas pruebas. Las restricciones de frecuencia de la base son básicas, no protección completa contra abuso o concurrencia.
