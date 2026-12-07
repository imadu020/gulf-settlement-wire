/* Gulf Settlement Wire — saved articles.
   Saves live in localStorage ONLY (this device, this browser). No accounts,
   nothing is sent anywhere. Each entry stores slug + title + url + category. */
(function () {
  var KEY = "gsw-saved-articles";

  function getSaved() {
    try {
      var raw = localStorage.getItem(KEY);
      var list = raw ? JSON.parse(raw) : [];
      return Array.isArray(list) ? list : [];
    } catch (e) {
      return [];
    }
  }

  function setSaved(list) {
    try {
      localStorage.setItem(KEY, JSON.stringify(list));
    } catch (e) { /* storage unavailable (private mode etc.) — saving just no-ops */ }
  }

  function isSaved(slug) {
    return getSaved().some(function (item) { return item.slug === slug; });
  }

  function toggle(item) {
    var list = getSaved();
    if (isSaved(item.slug)) {
      setSaved(list.filter(function (x) { return x.slug !== item.slug; }));
      return false;
    }
    list.push(item);
    setSaved(list);
    return true;
  }

  function paintButton(btn) {
    var on = isSaved(btn.getAttribute("data-slug"));
    btn.classList.toggle("is-saved", on);
    btn.setAttribute("aria-pressed", on ? "true" : "false");
    btn.textContent = on ? "Saved" : "Save";
  }

  function paintAll() {
    document.querySelectorAll("[data-save-btn]").forEach(paintButton);
  }

  function onClick(e) {
    var btn = e.target.closest ? e.target.closest("[data-save-btn]") : null;
    if (!btn) return;
    e.preventDefault();
    toggle({
      slug: btn.getAttribute("data-slug"),
      title: btn.getAttribute("data-title"),
      url: btn.getAttribute("data-url"),
      category: btn.getAttribute("data-category")
    });
    paintAll();
    renderSavedPage();
  }

  function renderSavedPage() {
    var host = document.getElementById("saved-list");
    if (!host) return;
    var list = getSaved();
    if (!list.length) {
      host.innerHTML = "";
      var empty = document.createElement("p");
      empty.className = "saved-empty";
      empty.textContent = "You haven't saved anything yet \u2014 tap Save on any post.";
      host.appendChild(empty);
      return;
    }
    host.innerHTML = "";
    var grid = document.createElement("div");
    grid.className = "saved-list";
    list.forEach(function (item) {
      var card = document.createElement("div");
      card.className = "post-card";

      var link = document.createElement("a");
      link.className = "card-link";
      link.href = item.url;
      var cat = document.createElement("span");
      cat.className = "cat";
      cat.textContent = item.category || "";
      var h = document.createElement("h3");
      h.textContent = item.title || item.slug;
      link.appendChild(cat);
      link.appendChild(h);
      card.appendChild(link);

      var btn = document.createElement("button");
      btn.type = "button";
      btn.className = "save-btn";
      btn.setAttribute("data-save-btn", "");
      btn.setAttribute("data-slug", item.slug);
      btn.setAttribute("data-title", item.title || "");
      btn.setAttribute("data-url", item.url);
      btn.setAttribute("data-category", item.category || "");
      card.appendChild(btn);

      grid.appendChild(card);
    });
    host.appendChild(grid);
    paintAll();
  }

  function run() {
    document.addEventListener("click", onClick);
    paintAll();
    renderSavedPage();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", run);
  } else { run(); }
})();
