const caseFacts = "Fictional example. I coordinated testing across six branches. My director approved the launch. I can be onsite at most one day a week. Job A is an AI Deployment Strategist needing rollout ownership and one day onsite. Job B needs three days onsite.";
const starters = {
  role: [
    "Check a role",
    "Start with the job ad alone. Quote one requirement that could rule me out and give me one question to ask the recruiter. Ask about my experience before scoring fit. Then recommend apply, maybe or pass. Keep role fit separate from shortlist chances. Without hiring data, say “shortlist chance unknown”. Here’s the ad…",
  ],
  sample: [
    "Would you apply?",
    caseFacts + " Compare both. What should I ask the recruiter about ownership? Wait for their reply. Only if a job fits, open Interview Studio for that role, ask one question, wait for my answer, then give feedback and let me retry.",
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
    "Final hour. Use only confirmed details from this chat. Give me six lines in 60 words or fewer. Include the time and my opening, two examples, one practice correction, one question to ask and practical checks. Flag gaps briefly. No timetable.",
  ],
};
const sessionBox = document.querySelector("#session");
const copyButton = document.querySelector("#copyStarter");
const starterText = document.querySelector("#starter");
const drill = document.querySelector("#drill");
const detail = document.querySelector("#promptDetail");
const rehearse = document.querySelector("#rehearse");
const coach = document.querySelector("#coach");

function chooseReply(reply) {
  const fits = reply === "accepted";
  for (const button of drill.querySelectorAll("[aria-pressed]")) {
    button.setAttribute("aria-pressed", String(button.id === reply));
  }
  document.querySelector("#decision").textContent = !reply ? "" : fits
    ? "Apply for A. Try Interview Studio below."
    : "Pass on both. A requires personal sign-off. B needs three days onsite. Try the other reply.";
  rehearse.hidden = !fits;
  coach.textContent = "";
  starterText.textContent = !reply ? starters.sample[1] : caseFacts + (fits
    ? " The recruiter confirms that coordinating testing counts for A. Compare the jobs. For A, open Interview Studio and ask what I did personally. Wait for my answer, give feedback and let me retry."
    : " The recruiter confirms personal sign-off is mandatory for A. Explain why neither job fits. Do not practise for either. Ask for another ad.");
  copyButton.textContent = "Copy example";
  if (reply) (fits ? rehearse : document.querySelector("#decision")).scrollIntoView({ block: "nearest" });
}
for (const button of drill.querySelectorAll("[aria-pressed]")) {
  button.addEventListener("click", () => chooseReply(button.id));
}
document.querySelector("#overclaim").addEventListener("click", () => {
  coach.textContent = "“I approved” overstates your role. Try again. What part was yours?";
  coach.scrollIntoView({ block: "nearest" });
});
document.querySelector("#accurate").addEventListener("click", () => {
  coach.textContent = "Your task and its scale are clear. Credit your director for sign-off.";
  coach.scrollIntoView({ block: "nearest" });
});

document.querySelectorAll("[data-mode]").forEach((button) => {
  button.addEventListener("click", () => {
    const mode = button.dataset.mode;
    const [title, prompt] = starters[mode];
    document.querySelector("#sessionName").textContent = title;
    document.querySelector("#instructions").textContent =
      mode === "sample"
        ? "Connect if asked. Choose “Try in chat” and paste the example over any starter."
        : "Connect if asked. Choose “Try in chat”, paste the starter and add your job ad.";
    drill.hidden = mode !== "sample";
    detail.open = drill.hidden;
    if (drill.hidden) {
      starterText.textContent = prompt;
      copyButton.textContent = "Copy starter";
    } else {
      chooseReply(null);
    }
    sessionBox.showModal();
    sessionBox.querySelector(".session-body").scrollTop = 0;
  });
});
async function copyText(source, button) {
  const value = source.textContent;
  let copied = false;
  try {
    await navigator.clipboard.writeText(value);
    copied = true;
  } catch {
    // Clipboard access can be denied or unavailable.
  }
  // The recruiter reply, interview mode or dialog may have changed while waiting.
  if (source.textContent !== value || source.closest("dialog:not([open])")) return;
  if (!copied) {
    const details = source.closest("details");
    if (details) details.open = true;
    source.scrollIntoView({ block: "nearest" });
    window.getSelection().selectAllChildren(source);
  }
  button.textContent = copied ? "Copied ✓" : "Text selected. Use Copy.";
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
  promptText.textContent = mode === "brief" ? starters.brief[1] :
    "Use the role and evidence already in this chat. If the role is missing, ask for its title or job ad. " +
    starters[mode][1];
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
