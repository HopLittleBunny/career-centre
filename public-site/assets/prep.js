(() => {
  const form = document.querySelector("#plan");
  const input = form.querySelector("input");
  const list = form.querySelector("#checkpoints");
  const summary = form.querySelector("#next-step");
  const save = form.querySelector("#prep-calendar");
  const local = new Intl.DateTimeFormat("en-AU", {
    weekday: "short", day: "numeric", month: "short", hour: "numeric", minute: "2-digit", timeZoneName: "short"
  });
  form.querySelector("#local-zone").textContent = local.resolvedOptions().timeZone.replaceAll("_", " ");
  form.hidden = false;

  function reset() {
    summary.textContent = "";
    list.replaceChildren();
    save.parentElement.hidden = true;
    save.removeAttribute("href");
  }
  input.addEventListener("input", reset);

  const hour = 3600000;
  const stages = [
    [48, "learn", "Learn about the company"],
    [24, "practise", "Practise a difficult question"],
    [1, "brief", "Review your final brief"]
  ];
  const stamp = ms => new Date(ms).toISOString().replace(/[-:]/g, "").split(".")[0] + "Z";

  form.addEventListener("submit", event => {
    event.preventDefault();
    reset();
    const at = new Date(input.value);
    const now = Date.now();
    // Detect skipped and repeated local times at daylight saving transitions.
    const later = new Date(at.getTime() + 24 * hour);
    const shift = later.getTimezoneOffset() - at.getTimezoneOffset();
    const utcWallTime = input.valueAsNumber;
    if (at.getTime() - at.getTimezoneOffset() * 60000 !== utcWallTime ||
        (shift > 0 && new Date(at.getTime() + shift * 60000).getTimezoneOffset() === later.getTimezoneOffset())) {
      summary.textContent = "That time is skipped or repeated in your time zone. Check the invitation and use the guides below.";
      return;
    }
    if (at <= now || at.getFullYear() > 9999) {
      summary.textContent = "Enter a future interview date and time.";
      return;
    }
    const calendar = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Career Centre//Interview Studio//EN"];
    for (const [hours, id, title] of stages) {
      const start = at.getTime() - hours * hour;
      if (start <= now) continue;
      const item = document.createElement("li");
      const link = document.createElement("a");
      link.href = "#" + id;
      link.textContent = title;
      item.append(local.format(start) + " · ", link);
      list.append(item);
      const url = "https://hoplittlebunny.github.io/career-centre/interview-studio.html#" + id;
      calendar.push("BEGIN:VEVENT", "UID:" + stamp(start) + "-" + id + "@hoplittlebunny.github.io",
        "DTSTAMP:" + stamp(now), "DTSTART:" + stamp(start), "DURATION:PT15M",
        "SUMMARY:" + title, "URL:" + url, "DESCRIPTION:Open your practice guide " + url,
        "BEGIN:VALARM", "ACTION:DISPLAY", "TRIGGER:PT0S", "DESCRIPTION:" + title,
        "END:VALARM", "END:VEVENT");
    }
    const remaining = at - now;
    summary.textContent = remaining <= hour ? "Start your final hour brief now." :
      remaining <= 24 * hour ? "Practise one answer now." :
      remaining <= 48 * hour ? "Start the company lesson now." : "Your 15-minute practice sessions";
    if (remaining <= 48 * hour) {
      const link = document.createElement("a");
      link.href = remaining <= hour ? "#brief" : remaining <= 24 * hour ? "#practise" : "#learn";
      link.textContent = summary.textContent;
      summary.replaceChildren(link);
    }
    if (!list.children.length) return;
    calendar.push("END:VCALENDAR", "");
    const ics = calendar.map(line => line.replace(/^(.{75})(?=.)/, "$1\r\n ")).join("\r\n");
    save.href = "data:text/calendar;charset=utf-8," + encodeURIComponent(ics);
    save.parentElement.hidden = false;
  });
})();
