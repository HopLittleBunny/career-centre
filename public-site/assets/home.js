const starters = {
  role: [
    "Check a role",
    "Compare this job with my CV. Recommend apply, maybe or pass. Cite one strength, one gap and my next step. Separate role fit from any rough shortlist estimate, explain uncertainty and do not invent numbers.",
  ],
  sample: [
    "Worth applying",
    "The sample candidate has led executive AI workshops. The role also calls for taking a pilot into production. Add a concrete example of a rollout, the decision you owned and the result. If you only advised the team, say so.\n\n78% illustrates role fit. It does not predict the chance of an interview or offer.",
  ],
  learn: [
    "Teach me",
    "Build a short learning plan from the role and interview format. Cover the employer, fundamentals and specialist skills. Distinguish verified facts from assumptions. Teach one concept with a relevant example, then ask one understanding check and wait. Adapt to my answer.",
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
    const interview = !["role", "sample"].includes(mode);
    document.querySelector("#sessionName").textContent = title;
    document.querySelector("#instructions").textContent =
      mode === "sample"
        ? "Example assessment"
        : interview
          ? "Paste this into ChatGPT or Claude with the job description and your experience. To switch, paste another starter into the same chat."
          : "Copy this into Career Centre with a job link or description and your CV.";
    starterText.textContent =
      (interview
        ? "Use the role and evidence already in this chat. Ask for anything essential that’s missing. "
        : "") +
      prompt +
      (interview && mode !== "brief"
        ? " Ask for the interview time and time zone if unknown. Plan only the remaining 48-hour, 24-hour and final-hour checkpoints. Do not schedule anything."
        : "");
    copyButton.hidden = mode === "sample";
    copyButton.textContent = "Copy starter";
    sessionBox.showModal();
  });
});
copyButton.addEventListener("click", async () => {
  try {
    await navigator.clipboard.writeText(starterText.textContent);
    copyButton.textContent = "Copied ✓";
  } catch {
    window.getSelection().selectAllChildren(starterText);
    copyButton.textContent = "Text selected. Use Copy.";
  }
});
document.querySelector(".desk details nav").addEventListener("click", () => {
  document.querySelector(".desk details").open = false;
});
