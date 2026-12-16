# HUMANS · 0.3 alpha
REDISCOVER HUMAN LOVE · VOLVAMOS A ABRAZARNOS

Código creado a partir del diálogo creativo entre una persona y ChatGPT. Piloto de una red social sin publicidad ni lucro privado. No es una versión final ni una plataforma ya publicada.

## Publicación (GitHub + Cloudflare Pages + Supabase)
1. Crear un proyecto nuevo en https://supabase.com. En SQL Editor ejecutar una vez `supabase/001_init.sql` completo. No ejecutar sobre una base existente sin copia de seguridad.
2. En el panel de Supabase copiar Project URL y publishable key (o legacy anon key). Editar `site/config.js`: `window.HUMANS_CONFIG = { url: 'https://TU-PROYECTO.supabase.co', key: 'TU_CLAVE_PUBLICA' };` Nunca usar secret/service_role ni contraseña de base de datos. La clave pública no es una credencial privilegiada.
3. Crear un repositorio GitHub, inicialmente privado para el piloto, y subir el contenido del ZIP conservando `site`, `supabase` y `tests`.
4. En Cloudflare Workers & Pages seleccionar la opción de continuar a Pages e importar el repositorio GitHub. Rama `main`, preset None, comando de compilación vacío (o `exit 0`), directorio de salida `site`, raíz del repositorio. No hay npm ni compilación. Deploy. El dominio asignado será visible en el panel.
5. En Supabase Authentication > URL Configuration: Site URL y Redirect URLs deben incluir la URL HTTPS exacta del sitio, con `/` final. Habilitar email/password, confirmación de correo y configurar SMTP autorizado para enviar a usuarios reales. Configurar límites, CAPTCHA y política de contraseña (mínimo 12). No abrir registros públicos antes de validar seguridad y moderación. El flujo de correo usa tokens en fragmento URL (implicit flow de Supabase).
6. Completar pruebas de aceptación de `TESTS.md` con tres cuentas independientes y verificar el SQL en el proyecto de pruebas. Revisar políticas y contacto legal antes de publicar el repositorio y abrir registros.

Alternativa: subir solo el contenido de `site/` por Direct Upload a Pages. No mezclar modalidades de despliegue en un mismo proyecto sin consultar documentación.

Documentación oficial:
- https://developers.cloudflare.com/pages/get-started/git-integration/
- https://developers.cloudflare.com/pages/framework-guides/deploy-anything/
- https://supabase.com/docs/guides/auth/redirect-urls
- https://supabase.com/docs/guides/getting-started/api-keys

## Vista local
`cd site && python -m http.server 8000` y abrir http://localhost:8000. Sin configurar backend, solo inicio, manifiesto, privacidad, generador de huella y audio. No se inventan cuentas ni mensajes.

## Alcance y decisiones
HTML/CSS/JS sin librerías externas: reduce dependencias y simplifica despliegue. Supabase REST/Auth/Storage y PostgreSQL. Chat con consulta cada 2,5 s mientras está abierto (no WebSocket). 100 mensajes recientes, sin paginación. Sesión persistente en localStorage; no guardar credenciales privadas allí. No cifrado E2E. Portadas públicas por enlace, advertencia explícita; no subir material sensible. Afinidades sensibles excluidas de esta versión. Audio original sintetizado, activación voluntaria.

Pendiente: voz, chat multimedia, salas grupales, constelaciones con membresía, eventos con asistencia, moderación administrativa visual, exportación de datos, votaciones, finanzas, traducciones, CAPTCHA, auditoría externa, retención y backups operativos. No activar donaciones hasta contar con marco jurídico y financiero. La declaración de edad no verifica identidad. Reportes quedan en tabla restringida para revisión manual por operador autorizado. No es suficiente para lanzamiento masivo.
