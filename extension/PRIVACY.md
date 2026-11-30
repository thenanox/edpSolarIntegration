# Privacy policy: EDP Solar → Home Assistant (unofficial extension)

_Last updated: 30 November 2026_

**Español.** La extensión solo observa las redirecciones del dominio de inicio
de sesión de EDP en Amazon Cognito
(`prd-accountlinking.auth.eu-west-1.amazoncognito.com`). Cuando una de ellas va
a `edpc://solar` con un código de autorización, guarda esa dirección en el
almacenamiento de sesión de Chrome hasta que pulsas **Copiar y borrar**; en ese
momento la copia a tu portapapeles y la borra. Chrome también la borra al
cerrarse. La extensión no envía ningún dato a ningún servidor, no usa
analítica, no lee páginas, contraseñas ni cookies, y no accede a Home
Assistant. El botón **Cerrar sesión web de EDP** borra, solo en tu navegador,
las cookies, la caché y el almacenamiento de los sitios de inicio de sesión de
EDP y de Cognito. No vendemos ni compartimos datos con nadie.

**English.** The extension only observes redirects on EDP's Amazon Cognito
sign-in host (`prd-accountlinking.auth.eu-west-1.amazoncognito.com`). When one
of them goes to `edpc://solar` with an authorization code, it keeps that
address in Chrome's session storage until you select **Copiar y borrar**,
which copies it to your clipboard and deletes it. Chrome also clears it when
it closes. The extension sends no data to any server, has no analytics, does
not read pages, passwords or cookies, and does not access Home Assistant. The
**Cerrar sesión web de EDP** button clears, in your browser only, cookies,
cache and storage for the EDP and Cognito sign-in sites. No data is sold or
shared with anyone.

Contact: open an issue at
<https://github.com/thenanox/edpSolarIntegration/issues>.
