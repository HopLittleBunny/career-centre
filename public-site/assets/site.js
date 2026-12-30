(() => {
  const tabRoot = document.querySelector("[data-tabs]");

  if (tabRoot) {
    const tabs = Array.from(tabRoot.querySelectorAll("[role='tab']"));
    const panels = Array.from(tabRoot.querySelectorAll("[role='tabpanel']"));

    const activateTab = (tab, moveFocus = false) => {
      const selected = tab.dataset.tab;

      tabs.forEach((candidate) => {
        const active = candidate === tab;
        candidate.setAttribute("aria-selected", String(active));
        candidate.tabIndex = active ? 0 : -1;
      });

      panels.forEach((panel) => {
        panel.hidden = panel.dataset.panel !== selected;
      });

      if (moveFocus) tab.focus();
      window.history.replaceState(null, "", `#${selected}`);
    };

    tabs.forEach((tab, index) => {
      tab.addEventListener("click", () => activateTab(tab));
      tab.addEventListener("keydown", (event) => {
        let targetIndex = null;
        if (event.key === "ArrowRight") targetIndex = (index + 1) % tabs.length;
        if (event.key === "ArrowLeft") targetIndex = (index - 1 + tabs.length) % tabs.length;
        if (event.key === "Home") targetIndex = 0;
        if (event.key === "End") targetIndex = tabs.length - 1;
        if (targetIndex === null) return;
        event.preventDefault();
        activateTab(tabs[targetIndex], true);
      });
    });

    const requested = window.location.hash.slice(1);
    const requestedTab = tabs.find((tab) => tab.dataset.tab === requested);
    if (requestedTab) activateTab(requestedTab);
  }

  const copyText = async (value) => {
    if (navigator.clipboard && window.isSecureContext) {
      await navigator.clipboard.writeText(value);
      return true;
    }

    const helper = document.createElement("textarea");
    helper.value = value;
    helper.setAttribute("readonly", "");
    helper.style.position = "fixed";
    helper.style.opacity = "0";
    document.body.appendChild(helper);
    try {
      helper.select();
      return document.execCommand("copy");
    } finally {
      helper.remove();
    }
  };

  const brief = document.querySelector(".job-brief");
  if (brief) {
    const fields = brief.querySelector(".brief-fields");
    const prompt = brief.querySelector("#job-prompt");
    const copy = brief.querySelector("[data-copy]");
    const save = brief.querySelector("#save-search");
    const context = brief.querySelector("#search-context");
    const previous = brief.querySelector("#previous-search");
    if (location.hash === "#return-search") {
      previous.open = true;
      for (const input of fields.querySelectorAll("input[required]")) input.value = "";
    }
    const pairs = Array.from(prompt.querySelectorAll("[data-field]"), span =>
      [span, document.getElementById(span.dataset.field)]);
    const render = () => {
      for (const [span, input] of pairs) {
        span.textContent = input.value.trim() || "[please specify]";
      }
      const read = id => fields.querySelector(id).value.trim();
      const limit = read("#target-limit");
      const applied = read("#prior-roles");
      const excluded = read("#excluded-roles");
      const interview = read("#interview-role");
      const sameRole = role => role.trim().toLowerCase() === interview.toLowerCase();
      const conflict = interview && (sameRole(excluded) || excluded.split(/[,;]/).some(sameRole));
      const updates = [
        limit && "Deal-breaker: " + limit,
        applied && "Already applied (skip repeat applications): " + applied,
        excluded && "Ruled out (do not recommend or rehearse): " + excluded,
        interview && "Interview: " + interview,
        interview && "If this role is ruled out or conflicts with my limits, stop and ask me to clarify. Only for an eligible role, ask for the invitation and offer Interview Studio.",
      ].filter(Boolean).join("\n");
      context.textContent = updates ? "\n" + updates : "";
      copy.dataset.copy = prompt.textContent;
      copy.disabled = pairs.some(([, input]) => input.required && !input.value.trim());
      brief.querySelector("#search-conflict").hidden = !conflict;
      if (conflict) copy.disabled = true;
      save.hidden = copy.disabled;
      brief.querySelector("#search-help").hidden = copy.disabled;
      if (copy.disabled) save.removeAttribute("href");
      else save.href = "data:text/plain;charset=utf-8," + encodeURIComponent(prompt.textContent);
      copy.querySelector("span").textContent = conflict ? "Check interview role" : copy.disabled ? "Add role and location" : "Copy search prompt";
    };
    fields.addEventListener("input", render);
    brief.querySelector("#brief-reset").addEventListener("click", () => {
      for (const input of fields.querySelectorAll("input")) input.value = input.defaultValue;
      render();
    });
    render();
    fields.hidden = copy.hidden = false;
  }

  document.querySelectorAll("article.prose blockquote").forEach((example) => {
    const button = document.createElement("button");
    button.type = "button";
    button.className = "button secondary";
    button.dataset.copy = example.innerText.trim() || example.textContent.trim();
    const label = document.createElement("span");
    label.setAttribute("aria-live", "polite");
    label.textContent = example.dataset.copyLabel || "Copy prompt";
    button.append(label);
    example.after(button);
  });

  const reply = document.querySelector("#recruiter-reply");
  if (reply) {
    const outcomes = {
      unknown: "Check B. Ask about office days and sign-off before preparing for it.",
      coordination: "Apply for B and C. Both fit the two-day limit and need testing experience.",
      attendance: "Skip B. Three days exceeds the two-day limit. Practise for C only.",
      authority: "Check B. The director signed off. Ask if coordination experience is enough before practising for B.",
    };
    const prompt = document.querySelector("#studio-starter");
    const role = prompt.querySelector("#practice-role");
    const original = role.textContent;
    const button = prompt.nextElementSibling;
    const updateShortlist = () => {
      document.querySelector("#shortlist-result").textContent = outcomes[reply.value];
      role.textContent = reply.value === "coordination"
        ? "Practise for B and C, two business analyst roles that require testing coordination."
        : original;
      button.dataset.copy = prompt.textContent.trim();
      button.querySelector("span").textContent = prompt.dataset.copyLabel;
    };
    reply.addEventListener("change", updateShortlist);
    updateShortlist();
    reply.closest("section").hidden = false;
  }

  document.querySelectorAll("[data-copy]").forEach((button) => {
    const label = button.querySelector("span:last-child");
    const original = label.textContent;
    let reset;

    button.addEventListener("click", async () => {
      const value = button.dataset.copy;
      let copied = false;
      try {
        copied = await copyText(value);
      } catch {
        // Browsers can reject clipboard access even on HTTPS.
      }
      if (button.disabled || button.dataset.copy !== value) return;
      clearTimeout(reset);
      if (!copied) {
        let source = button.previousElementSibling;
        // The illustrated setup steps only store their prompt on the button.
        if (source?.tagName !== "BLOCKQUOTE") {
          source = document.createElement("blockquote");
          source.textContent = value;
          button.before(source);
        }
        window.getSelection().selectAllChildren(source);
      }
      label.textContent = copied ? "Copied" : "Text selected. Use Copy.";
      reset = window.setTimeout(() => {
        if (!button.disabled) label.textContent = original;
      }, 1800);
    });
  });
})();
