chrome.runtime.onMessage.addListener((msg) => {
  nativePort.postMessage(msg);
});

nativePort.onMessage.addListener((response) => {
  if (response.action === "LOGOUT") {
    document.querySelector('[data-testid="menu"]').click();
    setTimeout(() => {
      document.querySelector('[title="Log out"]').click();
    }, 500);
  }
});
