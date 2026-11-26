(() => {
  document.documentElement.classList.add("js");

  const sidebar = document.getElementById("sidebar");
  const toggle = document.querySelector(".nav-toggle");

  const closeNavigation = () => {
    if (!sidebar || !toggle) return;
    sidebar.classList.remove("is-open");
    toggle.setAttribute("aria-expanded", "false");
  };

  if (sidebar && toggle) {
    toggle.addEventListener("click", () => {
      const open = sidebar.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", String(open));
    });

    sidebar.addEventListener("click", (event) => {
      if (event.target.closest("a") && window.matchMedia("(max-width: 860px)").matches) {
        closeNavigation();
      }
    });

    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape" && sidebar.classList.contains("is-open")) {
        closeNavigation();
        toggle.focus();
      }
    });
  }

  const search = document.getElementById("chapter-search");
  const status = document.getElementById("search-status");

  if (search && sidebar) {
    const links = Array.from(sidebar.querySelectorAll(".chapter-link"));
    const items = links.map((link) => link.closest("li")).filter(Boolean);

    const filterChapters = () => {
      const query = search.value.trim().toLowerCase();
      let visible = 0;

      items.forEach((item, index) => {
        const text = links[index].textContent.toLowerCase();
        const match = !query || text.includes(query);
        item.hidden = !match;
        if (match) visible += 1;
      });

      if (status) {
        status.textContent = query
          ? `${visible} chapter${visible === 1 ? "" : "s"} match`
          : "";
      }
    };

    search.addEventListener("input", filterChapters);

    document.addEventListener("keydown", (event) => {
      const tag = document.activeElement ? document.activeElement.tagName : "";
      if (event.key === "/" && !/^(INPUT|TEXTAREA|SELECT)$/.test(tag)) {
        event.preventDefault();
        search.focus();
      }
    });
  }

  const printButton = document.querySelector("[data-print]");
  if (printButton) {
    printButton.addEventListener("click", () => window.print());
  }

  const storageKey = "free-accessibility-guide-checks-v1";
  const boxes = Array.from(document.querySelectorAll(".task-check"));

  if (boxes.length) {
    let saved = {};
    try {
      saved = JSON.parse(localStorage.getItem(storageKey) || "{}");
    } catch (error) {
      saved = {};
    }

    boxes.forEach((box) => {
      const key = box.dataset.key;
      if (key && Object.prototype.hasOwnProperty.call(saved, key)) {
        box.checked = Boolean(saved[key]);
      }

      box.addEventListener("change", () => {
        if (!key) return;
        saved[key] = box.checked;
        try {
          localStorage.setItem(storageKey, JSON.stringify(saved));
        } catch (error) {
          // Private browsing or storage limits: the checklist still works.
        }
      });
    });
  }
})();
