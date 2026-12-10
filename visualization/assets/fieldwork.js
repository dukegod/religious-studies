const filters = document.querySelector(".filters");
const cards = [...document.querySelectorAll("[data-theme]")];
const count = document.querySelector("#place-count");

filters.hidden = false;
filters.addEventListener("click", (event) => {
  const selected = event.target.closest("button[data-filter]");
  if (!selected) return;

  for (const button of filters.querySelectorAll("button")) {
    button.setAttribute("aria-pressed", String(button === selected));
  }

  const theme = selected.dataset.filter;
  for (const card of cards) {
    card.hidden = theme !== "all" && !card.dataset.theme.split(" ").includes(theme);
  }

  count.textContent = `显示 ${cards.filter((card) => !card.hidden).length} 处地点`;
});
