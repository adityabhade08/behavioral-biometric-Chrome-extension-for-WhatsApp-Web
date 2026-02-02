document.addEventListener("keydown", () => {
  chrome.runtime.sendMessage({ event: "key" });
});
