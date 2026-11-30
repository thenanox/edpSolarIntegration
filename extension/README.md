# EDP Solar → Home Assistant (Chrome extension, unofficial)

Spanish EDP Solar accounts sign in through EDP's web login, which only returns
to the mobile app address `edpc://solar?code=…&state=…`. Browsers cannot open
that address, so the integration asks you to paste it. This extension catches
that one redirect and gives you a **Copy** button, so you no longer need
Developer Tools.

Not affiliated with EDP or Home Assistant.

## Use

1. Install the extension (Chrome Web Store, or load it unpacked, below).
2. In Home Assistant, add **EDP Solar** and choose **España**.
3. Open the address Home Assistant shows, in the same Chrome profile, and sign in.
4. The tab changes to "Retorno de EDP recibido". Select **Copiar y borrar**.
5. Paste it into the Home Assistant form. It is single-use and expires in minutes.

## What it can and cannot see

- It watches redirects on one host only:
  `prd-accountlinking.auth.eu-west-1.amazoncognito.com` (EDP's Amazon Cognito login).
  It acts only when the redirect goes to `edpc://solar` with `code` and `state`.
- It keeps that address in Chrome's session storage until you copy it, then
  deletes it. Session storage is also cleared when Chrome closes.
- It sends nothing anywhere. No analytics, no network requests, no access to
  EDP pages, passwords, cookies or Home Assistant.
- **Cerrar sesión web de EDP** clears browser data (cookies, cache, storage)
  for the EDP and Cognito login sites only, so the next login asks again. It
  does not touch the refresh token Home Assistant keeps.

Permissions: `webRequest` + the single host above (to see the redirect),
`storage` (session storage), `clipboardWrite` (the copy button) and
`browsingData` (the log-out button).

## Load unpacked (testing)

1. `chrome://extensions` → enable **Developer mode**.
2. **Load unpacked** → choose this `extension/` folder.

## Build the store package

```sh
./build.sh   # → dist/edp-solar-ha-extension-<version>.zip
```

The zip holds only the files the extension runs. Store assets (icon source,
screenshot, promo tile) and the listing text are in [`store/`](store/).
Privacy policy: [`PRIVACY.md`](PRIVACY.md).
