const catalog = document.querySelector(".catalog");
if (catalog) {
  const input = catalog.querySelector("input");
  const filters = catalog.querySelectorAll("[data-filter]");
  const cards = Array.from(catalog.querySelectorAll("article"));
  const more = catalog.querySelector(".more button");
  const empty = document.querySelector("#empty");
  const normalize = (text) =>
    text
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "")
      .toLowerCase()
      .replace(/[’']/g, "")
      .replace(/[^a-z0-9]+/g, " ")
      .trim();
  const pageSize = 9;
  let filter = "all";
  let limit = pageSize;
  const labels = new Map(
    Array.from(filters, (button) => [
      button.dataset.filter,
      button.textContent,
    ]),
  );
  const entries = cards.map((card) => {
    const tags = card.dataset.tags.split(" ");
    const title = normalize(card.querySelector(".entry b").textContent);
    const text = normalize(
      [
        title,
        title.replaceAll(" ", ""),
        card.querySelector("small").textContent,
        card.dataset.search,
        ...tags,
        ...tags.map((tag) => labels.get(tag)),
      ].join(" "),
    );
    return { card, tags, text };
  });

  function update() {
    const words = normalize(input.value).split(" ");
    let total = 0;
    for (const { card, tags, text } of entries) {
      const match =
        (filter === "all" || tags.includes(filter)) &&
        words.every((word) => text.includes(word));
      if (match) total++;
      card.hidden = !match || total > limit;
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
  // Keep this history entry independent of other tabs and fresh catalogue visits.
  function save() {
    history.replaceState(
      {
        ...history.state,
        catalog: { query: input.value, filter, limit },
      },
      "",
    );
  }
  function restore() {
    const saved = history.state?.catalog;
    if (saved) {
      input.value = saved.query;
      filter = saved.filter;
      limit = saved.limit;
    }
    update();
  }
  function reset(count) {
    input.value = "";
    filter = "all";
    limit = count;
    update();
    save();
  }

  input.addEventListener("input", () => {
    limit = pageSize;
    update();
    save();
  });
  for (const button of filters)
    button.addEventListener("click", () => {
      filter = button.dataset.filter;
      limit = pageSize;
      update();
      save();
    });
  more.addEventListener("click", () => {
    const hidden = cards.filter((card) => card.hidden);
    limit += pageSize;
    update();
    save();
    hidden
      .find((card) => !card.hidden)
      ?.querySelector("a")
      .focus({ preventScroll: true });
  });
  empty.querySelector("button").addEventListener("click", () => {
    reset(pageSize);
    input.focus();
  });

  for (const link of document.querySelectorAll(
    'a[href="#games"], a[href="/#games"]',
  )) {
    link.addEventListener("click", (event) => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey)
        return;
      // A repeat click on the current fragment does not fire hashchange.
      if (location.hash === "#games") reset(cards.length);
    });
  }
  window.addEventListener("hashchange", () => {
    if (history.state?.catalog) return;
    if (location.hash === "#games") reset(cards.length);
    else save();
  });
  window.addEventListener("popstate", restore);
  window.addEventListener("pageshow", restore);
  restore();
  if (!history.state?.catalog) save();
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
