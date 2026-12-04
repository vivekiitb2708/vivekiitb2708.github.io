"use strict";

const $ = (selector) => document.querySelector(selector);
const all = (selector) => Array.from(document.querySelectorAll(selector));
const theme = $("#theme");
function labelTheme() {
  const target =
    document.documentElement.dataset.theme === "dark" ? "light" : "dark";
  theme.setAttribute("aria-label", "Switch to " + target + " mode");
  theme.title = theme.getAttribute("aria-label");
}
theme.addEventListener("click", () => {
  const next =
    document.documentElement.dataset.theme === "dark" ? "light" : "dark";
  document.documentElement.dataset.theme = next;
  try {
    localStorage.setItem("portfolio-theme", next);
  } catch {}
  labelTheme();
});
labelTheme();

const progress = $(".progress");
function showProgress() {
  const available = document.documentElement.scrollHeight - innerHeight;
  const ratio =
    available > 0 ? Math.min(1, Math.max(0, scrollY / available)) : 1;
  progress.style.transform = "scaleX(" + ratio + ")";
}
addEventListener("scroll", showProgress, { passive: true });
addEventListener("resize", showProgress);
addEventListener("load", showProgress);

function setupHome() {
  const projects = all(".project");
  const shortcut = $("#palette-open kbd");
  shortcut.textContent = /Mac|iPhone|iPad/.test(navigator.platform)
    ? "⌘ K"
    : "Ctrl K";
  const query = $("#search");
  let category = "All";
  function filterProjects() {
    const term = query.value.trim().toLowerCase();
    let count = 0;
    for (const card of projects) {
      card.hidden =
        (category !== "All" && category !== card.dataset.category) ||
        !card.dataset.search.toLowerCase().includes(term);
      if (!card.hidden) count++;
    }
    $("#count").textContent = count + " of " + projects.length + " projects";
    $("#empty").hidden = count > 0;
    for (const b of all("#filters button"))
      b.setAttribute("aria-pressed", String(b.textContent === category));
    showProgress();
  }
  query.addEventListener("input", filterProjects);
  $("#filters").addEventListener("click", (event) => {
    if (event.target.tagName !== "BUTTON") return;
    category = event.target.textContent;
    filterProjects();
  });
  function clearFilters() {
    query.value = "";
    category = "All";
    filterProjects();
  }
  $("#reset").addEventListener("click", () => {
    clearFilters();
    query.focus();
  });

  const role = $("#role");
  const rules = JSON.parse($("#role-data").textContent);
  const results = $("#role-results");
  function textNode(tag, content) {
    const element = document.createElement(tag);
    element.textContent = content;
    return element;
  }
  function addLink(parent, label, href) {
    const anchor = textNode("a", label);
    anchor.href = href;
    parent.append(anchor);
  }
  role.addEventListener("change", () => {
    const selection = rules[role.value];
    results.replaceChildren();
    results.hidden = !selection;
    for (const card of projects) card.classList.remove("recommended");
    if (!selection) return;
    clearFilters();
    const [summary, names, skills] = selection;
    results.append(
      textNode("p", summary),
      textNode("p", "Matched skills · " + skills),
    );
    const links = document.createElement("div");
    links.className = "role-links";
    for (const name of names) {
      const card = projects.find((item) => item.dataset.name === name);
      card.classList.add("recommended");
      addLink(links, name, card.querySelector("details a").href);
    }
    results.append(
      links,
      textNode(
        "small",
        "Curated matches based on the methods used in each project.",
      ),
    );
    const actions = document.createElement("div");
    actions.className = "role-links";
    addLink(actions, "Download résumé", "/assets/vivek-verma-profile.pdf");
    addLink(actions, "Get in touch", "#contact");
    results.append(actions);
  });

  const menu = $("#menu");
  const menuButton = $("#menu-button");
  function showMenu(open) {
    menu.hidden = !open;
    menuButton.setAttribute("aria-expanded", String(open));
    menuButton.setAttribute(
      "aria-label",
      (open ? "Close" : "Open") + " navigation",
    );
  }
  menuButton.addEventListener("click", () => showMenu(menu.hidden));
  document.addEventListener("click", (e) => {
    if (!menu.contains(e.target) && !menuButton.contains(e.target))
      showMenu(false);
    if (e.target.closest("#menu a")) showMenu(false);
  });

  const palette = $("#palette");
  const paletteQuery = $("#palette-query");
  const paletteResults = $("#palette-results");
  const entries = [
    ...all("#menu a").map((a) => [
      a.textContent,
      a.getAttribute("href"),
      a.textContent,
    ]),
    ...projects.map((p) => [
      p.dataset.name,
      p.querySelector("details a").getAttribute("href"),
      p.dataset.search,
    ]),
  ];
  function updatePalette() {
    const search = paletteQuery.value.trim().toLowerCase();
    paletteResults.replaceChildren();
    for (const [label, url, terms] of entries) {
      if (terms.toLowerCase().includes(search))
        addLink(paletteResults, label, url);
    }
    $("#palette-empty").hidden = paletteResults.childElementCount !== 0;
  }
  function openPalette() {
    if (palette.open) return;
    showMenu(false);
    paletteQuery.value = "";
    updatePalette();
    palette.showModal();
    paletteQuery.focus();
  }
  $("#palette-open").addEventListener("click", openPalette);
  $("#close-palette").addEventListener("click", () => palette.close());
  paletteQuery.addEventListener("input", updatePalette);
  palette.addEventListener("click", (e) => {
    if (
      e.target.closest("a") ||
      (e.target === palette && !e.target.matches(":hover"))
    )
      palette.close();
  });
  palette.addEventListener("keydown", (e) => {
    const options = Array.from(paletteResults.children);
    if (!options.length) return;
    const index = options.indexOf(document.activeElement);
    if (e.key === "ArrowDown" || e.key === "ArrowUp") {
      e.preventDefault();
      const next =
        e.key === "ArrowDown"
          ? (index + 1) % options.length
          : index <= 0
            ? options.length - 1
            : index - 1;
      options[next].focus();
    }
    if (e.key === "Enter" && e.target === paletteQuery) {
      e.preventDefault();
      options[0].click();
    }
  });
  document.addEventListener("keydown", (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
      e.preventDefault();
      if (palette.open) palette.close();
      else openPalette();
    }
    if (e.key === "Escape" && !menu.hidden) {
      showMenu(false);
      menuButton.focus();
    }
  });
  const sectionLinks = all("#menu a,.primary a");
  const sections = all("main section[id]");
  function activeSection() {
    let current = sections[0];
    for (const section of sections) {
      if (section.getBoundingClientRect().top <= 115) current = section;
    }
    for (const a of sectionLinks) {
      if (a.hash === "#" + current.id)
        a.setAttribute("aria-current", "location");
      else a.removeAttribute("aria-current");
    }
  }
  addEventListener("scroll", activeSection, { passive: true });
  activeSection();
  $("#note-filter").addEventListener("change", (e) => {
    for (const note of all(".note"))
      note.hidden =
        e.target.value !== "All topics" &&
        note.dataset.topic !== e.target.value;
  });
  $("#print").addEventListener("click", () => window.print());
  async function copyText(value, message) {
    try {
      await navigator.clipboard.writeText(value);
      $("#copied").textContent = message;
    } catch {
      $("#copied").textContent = "Select and copy: " + value;
    }
  }
  $("#copy").addEventListener("click", () =>
    copyText("vivekiitb2708@gmail.com", "Email address copied."),
  );
  $("#copy-profile").addEventListener("click", () =>
    copyText("https://github.com/vivekiitb2708", "GitHub profile link copied."),
  );
  function revealHash() {
    const card = document.getElementById(location.hash.slice(1));
    if (!card?.matches(".project")) return;
    if (card.hidden) clearFilters();
    card.querySelector("details").open = true;
  }
  addEventListener("hashchange", revealHash);
  revealHash();
}
if ($("#home")) setupHome();
