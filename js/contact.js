document.querySelector("[data-contact-email]")?.addEventListener("click", (event) => {
  event.preventDefault();
  const address = event.currentTarget.textContent.trim().replace(" AT ", "@").replaceAll(" dot ", ".");
  window.location.href = `mailto:${address}`;
});
