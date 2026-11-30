const CALLBACK_PROTOCOL = "edpc:";
const CALLBACK_HOST = "solar";
const COGNITO_URLS = [
  "https://prd-accountlinking.auth.eu-west-1.amazoncognito.com/*",
];
const EDP_LOGIN_ORIGINS = [
  "https://www.edpsolarportal.edp.com",
  "https://login.edp.pt",
  "https://login.edpenergia.es",
  "https://prd-accountlinking.auth.eu-west-1.amazoncognito.com",
];

function isEdpCallback(redirectUrl) {
  try {
    const url = new URL(redirectUrl);
    return (
      url.protocol === CALLBACK_PROTOCOL &&
      url.hostname === CALLBACK_HOST &&
      url.searchParams.has("code") &&
      url.searchParams.has("state")
    );
  } catch {
    return false;
  }
}

async function showResult(tabId) {
  if (tabId < 0) {
    await chrome.tabs.create({ url: chrome.runtime.getURL("success.html") });
    return;
  }
  await chrome.tabs.update(tabId, { url: chrome.runtime.getURL("success.html") });
}

chrome.webRequest.onBeforeRedirect.addListener(
  async (details) => {
    if (!isEdpCallback(details.redirectUrl)) {
      return;
    }

    // This is a one-time OAuth result, kept only in session storage until copied.
    await chrome.storage.session.set({ callbackUrl: details.redirectUrl });
    await showResult(details.tabId);
  },
  { urls: COGNITO_URLS, types: ["main_frame"] },
);

chrome.action.onClicked.addListener(async () => {
  await chrome.tabs.create({ url: chrome.runtime.getURL("success.html") });
});

chrome.runtime.onMessage.addListener((message) => {
  if (message?.type !== "logout") {
    return undefined;
  }

  return (async () => {
    await chrome.storage.session.clear();
    await chrome.browsingData.remove(
      { origins: EDP_LOGIN_ORIGINS },
      {
        cache: true,
        cacheStorage: true,
        cookies: true,
        indexedDB: true,
        localStorage: true,
        serviceWorkers: true,
      },
    );
  })();
});
