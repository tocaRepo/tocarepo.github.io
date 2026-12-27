const catalog = document.querySelector(".catalog");
if (catalog) {
  const input = catalog.querySelector("input");
  const filters = catalog.querySelectorAll("[data-filter]");
  const cards = Array.from(catalog.querySelectorAll("article"));
  const more = catalog.querySelector(".more button");
  const empty = document.querySelector("#empty");
  const normalize = (text) =>
    text
      .toLowerCase()
      .replace(/[’']/g, "")
      .replace(/[^a-z0-9]+/g, " ")
      .trim();
  let filter = "all";
  let limit = 9;
  const entries = cards.map((card) => ({
    card,
    tags: card.dataset.tags.split(" "),
    text: normalize(
      [
        card.dataset.search,
        card.dataset.tags,
        card.querySelector(".entry").textContent,
      ].join(" "),
    ),
  }));
  function update() {
    const words = normalize(input.value).split(" ");
    let total = 0;
    for (const { card, tags, text } of entries) {
      const match =
        (filter === "all" || tags.includes(filter)) &&
        words.every((word) => text.includes(word));
      card.hidden = !match || ++total > limit;
    }
    for (const button of filters)
      button.setAttribute(
        "aria-pressed",
        String(filter === button.dataset.filter),
      );
    document.querySelector("#total").textContent = total;
    more.hidden = total <= limit;
    empty.hidden = total !== 0;
  }
  input.addEventListener("input", () => {
    limit = 9;
    update();
  });
  for (const button of filters)
    button.addEventListener("click", () => {
      filter = button.dataset.filter;
      limit = 9;
      update();
    });
  more.addEventListener("click", () => {
    const hidden = cards.filter((card) => card.hidden);
    limit += 9;
    update();
    hidden
      .find((card) => !card.hidden)
      ?.querySelector("a")
      .focus({ preventScroll: true });
  });
  empty.querySelector("button").addEventListener("click", () => {
    filter = "all";
    input.value = "";
    update();
    input.focus();
  });
  update();
  window.addEventListener("pageshow", update);
}
const menu = document.querySelector("header");
document.addEventListener("click", (e) => {
  if (!e.target.closest("summary"))
    menu.querySelectorAll("details").forEach((d) => (d.open = false));
});
document.addEventListener("keydown", (e) => {
  if (e.key === "Escape")
    menu.querySelectorAll("details[open]").forEach((d) => {
      d.open = false;
      d.querySelector("summary").focus();
    });
});
const viewer = document.querySelector("dialog");
if (viewer && viewer.showModal) {
  const images = [...document.querySelectorAll(".shots a")];
  const large = viewer.querySelector("img");
  let current = 0;
  function display(i) {
    current = (i + images.length) % images.length;
    large.src = images[current].href;
    large.alt = images[current].querySelector("img").alt;
  }
  images.forEach((a, i) =>
    a.addEventListener("click", (e) => {
      if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      e.preventDefault();
      display(i);
      viewer.showModal();
    }),
  );
  viewer.addEventListener("click", (e) => {
    if (e.target.dataset.step) display(current + Number(e.target.dataset.step));
    if (e.target === viewer) viewer.close();
  });
  viewer.addEventListener("keydown", (e) => {
    if (e.key === "ArrowRight") display(current + 1);
    if (e.key === "ArrowLeft") display(current - 1);
  });
}

// A local event for future consent-aware analytics. No storage or network requests.
document.addEventListener("click", (event) => {
  const link = event.target.closest(
    'a[href^="https://play.google.com/store/apps/details?id="]',
  );
  if (link)
    document.dispatchEvent(
      new CustomEvent("playstore-click", {
        detail: {
          package: new URL(link.href).searchParams.get("id"),
          page: location.pathname,
        },
      }),
    );
});
