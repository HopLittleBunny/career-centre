const starters = {
  role: [
    "Check a role",
    "Start with the job ad alone. Quote one requirement that could rule me out and give me one question to ask the recruiter. Ask about my experience before scoring fit. Then recommend apply, maybe or pass. Keep role fit separate from shortlist chances. Without hiring data, say “shortlist chance unknown”. Here’s the ad…",
  ],
  sample: [
    "Which role fits?",
    "Fictional example. I ran workshops and coordinated testing. My director approved the launch. I can be onsite at most one day a week.\n\nRole A needs an AI Deployment Strategist onsite one day. Role B needs a rollout lead onsite three days.\n\nCompare both. In Interview Studio, ask one question for the job that fits, wait for my answer, then give feedback and let me retry.",
  ],
  learn: [
    "Teach me",
    "Build a short learning plan from the role and interview format. Begin with Module 1 about the company. Cover the employer, fundamentals and specialist skills. Distinguish verified facts from assumptions. Teach one concept with a relevant example, then ask one understanding check and wait. Adapt to my answer.",
  ],
  practice: [
    "Practise with me",
    "Use my actual experience. Ask one role-specific question at a time. Wait for my complete answer. Identify one strength, suggest one specific improvement and offer a retry. Keep my own words and facts. Use a fresh question later to check progress.",
  ],
  mock: [
    "Interview me",
    "Run a realistic mock interview matched to the job and stage. Ask one fresh question at a time. Wait for me to finish. No hints or coaching until the end. Allow skips and an early finish. Assess completed answers against role criteria with specific evidence and next steps. Confirm before switching modes mid-interview and leave an interrupted mock unscored.",
  ],
  brief: [
    "Final hour",
    "Give me a one-page final brief now. Include my opening, two real examples, the most useful feedback from practice, two questions to ask and last-minute logistics. Flag any missing evidence. Keep it short enough to read in two minutes.",
  ],
};
const sessionBox = document.querySelector("#session");
const copyButton = document.querySelector("#copyStarter");
const starterText = document.querySelector("#starter");
document.querySelectorAll("[data-mode]").forEach((button) => {
  button.addEventListener("click", () => {
    const mode = button.dataset.mode;
    const [title, prompt] = starters[mode];
    document.querySelector("#sessionName").textContent = title;
    document.querySelector("#instructions").textContent =
      "Copy this, choose “Try in chat” and replace any prefilled question. Keep Career Centre selected." +
      (mode === "sample" ? "" : " Add the job description. You can share your experience later.");
    document.querySelector("#sampleCheck").hidden = mode !== "sample";
    starterText.textContent = prompt;
    copyButton.textContent = mode === "sample" ? "Copy example" : "Copy starter";
    sessionBox.showModal();
  });
});
async function copyText(source, button) {
  try {
    await navigator.clipboard.writeText(source.textContent);
    button.textContent = "Copied ✓";
  } catch {
    const details = source.closest("details");
    if (details) details.open = true;
    window.getSelection().selectAllChildren(source);
    button.textContent = "Text selected. Use Copy.";
  }
}
copyButton.addEventListener("click", () => copyText(starterText, copyButton));
document.querySelector(".desk details nav").addEventListener("click", () => {
  document.querySelector(".desk details").open = false;
});

const studio = document.querySelector("#interview-studio");
const find = (selector) => studio.querySelector(selector);
const wave = find("svg");
for (let i = 0; i < 28; i++) {
  const line = document.createElementNS(wave.namespaceURI, "path");
  line.setAttribute(
    "d",
    `M0 100 C90 ${80 - i * 3} 120 ${188 - i * 5} 205 80 S290 ${i * 7} 340 44`,
  );
  line.setAttribute("stroke", `hsl(${199 + i * 1.5} 97% 74%)`);
  line.setAttribute("stroke-width", "0.8");
  wave.append(line);
}
const examples = {
  learn: [
    "When is a pilot ready to scale?",
    "A pilot tests whether an idea works. Before rolling it out, check the cost per task, the error rate and who handles mistakes.",
    "Check your understanding",
    "Your pilot saves five minutes per case. What would you need to know before recommending a rollout?",
    "lesson",
  ],
  practice: [
    "“What did you personally own in the rollout?”",
    "“We worked closely with the business to get the pilot into production.”",
    "Coach · Try again",
    "You’ve explained what the team did. Pick one decision you made. What did you change, and how did you know it worked?",
    "practice",
  ],
  mock: [
    "“The pilot is accurate, but no one uses it. What would you do first?”",
    "Answer as if you were speaking to the hiring manager. You can skip a question or finish early.",
    "Mock interview",
    "You’ll get feedback at the end. The interviewer will look for a clear decision and the evidence behind it.",
    "mock interview",
  ],
  brief: [
    "One hour to go. What should you remember?",
    "Lead with the decision you owned. Have one example ready where you recommended stopping a pilot.",
    "Ask the interviewer",
    "“What usually stops a successful pilot from reaching production here?”",
    "final brief",
  ],
};

const modes = [...studio.querySelectorAll("[data-preview]")];
const copy = find("#copy");
const promptText = find("#prompt");
function selectMode(button) {
  const mode = button.dataset.preview;
  const [question, answer, label, coaching, action] = examples[mode];
  modes.forEach((item) =>
    item.setAttribute("aria-pressed", String(item === button)),
  );
  find("article h3").textContent = question;
  find("blockquote").textContent = answer;
  find("aside small").textContent = label;
  find("aside p").textContent = coaching;
  find("details").open = false;
  copy.textContent = "Copy " + action + " prompt";
  promptText.textContent =
    "Use the role and evidence already in this chat. Ask for anything essential that’s missing. " +
    starters[mode][1] +
    (mode !== "brief"
      ? " Ask for the interview time and time zone if unknown. Plan only the remaining 48-hour, 24-hour and final-hour checkpoints. Do not schedule anything."
      : "");
}
copy.addEventListener("click", () => copyText(promptText, copy));
modes.forEach((button) =>
  button.addEventListener("click", () => selectMode(button)),
);
studio.querySelectorAll("[data-select]").forEach((link) =>
  link.addEventListener("click", () => {
    const button = modes.find(
      (item) => item.dataset.preview === link.dataset.select,
    );
    selectMode(button);
    button.focus({ preventScroll: true });
    find("nav").scrollIntoView({ block: "start" });
  }),
);
selectMode(find('[data-preview="practice"]'));
