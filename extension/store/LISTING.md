# Chrome Web Store: ficha y respuestas

Texto listo para pegar en el panel de desarrollador.

## Ficha

- **Nombre:** sale del manifest.
- **Resumen:** sale del manifest.
- **Categoría:** Herramientas para desarrolladores (o Productividad).
- **Idioma:** español.
- **Descripción:**

  > Ayudante no oficial para la integración EDP Solar de Home Assistant con
  > cuentas de España. El acceso web de EDP termina en una dirección de su app
  > móvil (edpc://solar) que el navegador no puede abrir. La extensión detecta
  > esa última redirección y te da un botón para copiarla y pegarla en
  > Home Assistant, sin herramientas de desarrollador.
  >
  > Solo vigila el dominio de inicio de sesión de EDP en Amazon Cognito. No lee
  > páginas, contraseñas ni cookies; no envía datos a ningún sitio. El retorno se
  > guarda en la sesión del navegador hasta que lo copias, y entonces se borra.
  >
  > No está afiliada a EDP ni a Home Assistant. Código y ayuda:
  > https://github.com/thenanox/edpSolarIntegration

- **Icono de la tienda:** `../icons/icon128.png`.
- **Captura (1280×800):** `screenshot-1280x800.png`.
- **Mosaico promocional pequeño (440×280):** `promo-440x280.png`.
- **Web:** https://github.com/thenanox/edpSolarIntegration
- **Visibilidad recomendada:** oculta (*unlisted*). Solo la instala quien tenga
  el enlace, que va en el README de la integración.

## Prácticas de privacidad

- **Finalidad única:** copiar el retorno del inicio de sesión de EDP Solar
  (edpc://solar?code=…) para pegarlo en la integración de Home Assistant.
- **Justificación de `webRequest`:** detectar la redirección final del inicio
  de sesión de EDP hacia edpc://solar, que el navegador no puede abrir. Solo
  escucha, no bloquea ni cambia peticiones.
- **Justificación del permiso de host:** se limita al dominio de inicio de sesión
  de EDP en Amazon Cognito, que es el que emite esa redirección.
- **Justificación de `storage`:** guardar el retorno en el almacenamiento de
  sesión hasta que el usuario lo copia; después se borra.
- **Justificación de `clipboardWrite`:** el botón "Copiar y borrar" pone el
  retorno en el portapapeles.
- **Justificación de `browsingData`:** el botón "Cerrar sesión web de EDP"
  borra las cookies y el almacenamiento de los sitios de inicio de sesión de EDP
  y Cognito, para poder entrar con otra cuenta.
- **Código remoto:** no, todo el código va en el paquete.
- **Datos de usuario:** marca "Información de autenticación" (el código de un
  solo uso pasa por la extensión) y aclara que no sale del navegador. Marca las
  tres certificaciones: no se venden datos, no se usan para fines ajenos a la
  finalidad única y no se usan para crédito.
- **Política de privacidad (URL):**
  https://github.com/thenanox/edpSolarIntegration/blob/es-oauth-test/extension/PRIVACY.md
