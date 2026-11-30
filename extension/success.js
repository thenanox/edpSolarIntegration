const status = document.querySelector("#status");
const copyButton = document.querySelector("#copy");
const logoutButton = document.querySelector("#logout");
let callbackUrl = null;

async function loadCallback() {
  const { callbackUrl: storedUrl } = await chrome.storage.session.get("callbackUrl");
  if (!storedUrl) {
    status.textContent = "Todavía no hay un retorno. Inicia el acceso de EDP desde Home Assistant.";
    return;
  }
  callbackUrl = storedUrl;
  status.textContent = "El retorno está listo. Cópialo y vuelve a Home Assistant.";
  copyButton.hidden = false;
}

copyButton.addEventListener("click", async () => {
  try {
    await navigator.clipboard.writeText(callbackUrl);
    await chrome.storage.session.remove("callbackUrl");
    callbackUrl = null;
    copyButton.hidden = true;
    status.textContent = "Copiado y borrado de la extensión. Pégalo ahora en Home Assistant.";
  } catch {
    status.textContent = "Chrome no pudo copiarlo. Cierra esta pestaña, vuelve a iniciar el acceso y prueba otra vez.";
  }
});

logoutButton.addEventListener("click", async () => {
  logoutButton.disabled = true;
  status.textContent = "Cerrando la sesión web de EDP…";
  try {
    await chrome.runtime.sendMessage({ type: "logout" });
    callbackUrl = null;
    copyButton.hidden = true;
    status.textContent = "Sesión web cerrada. El próximo acceso pedirá entrar de nuevo.";
  } catch {
    status.textContent = "No se pudo cerrar la sesión. Cierra Chrome y vuelve a abrir la extensión.";
    logoutButton.disabled = false;
  }
});

loadCallback();
