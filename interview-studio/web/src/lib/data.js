export const MODULES = [
  { id: 'company', title: 'Company & motivation', description: 'Connect their work to your reasons for joining.', minutes: 12 },
  { origin: 'fictional_sample', id: 'stories', title: 'Your strongest stories', description: 'Make your contribution and outcomes clear.', minutes: 20 },
  { origin: 'fictional_sample', id: 'stakeholders', title: 'Stakeholder judgment', description: 'Explain trade-offs and handle disagreement.', minutes: 15 },
  { origin: 'fictional_sample', id: 'scenarios', title: 'Role-specific scenarios', description: 'Work through decisions you may face.', minutes: 20 },
  { id: 'gaps', title: 'Honest gap handling', description: 'Show adjacent strengths without overstating them.', minutes: 12 },
  { id: 'assessment', title: 'Assessment capture', description: 'Capture answers for a separate readiness review.', minutes: 25 }
];

export const QUESTIONS = [
  { id: 'p-company', family: 'motivation-personal', module: 'company', mode: 'practice', text: 'What interests you about this company and this role, and how does it connect to work you have actually done?', outline: ['One accurate fact from a company source.', 'Why that matters to you.', 'A relevant example from your own experience.'], criteria: ['Accurate company understanding', 'Specific personal connection', 'Relevance to the role'] },
  { id: 'p-stories', family: 'achievement-ownership', module: 'stories', mode: 'practice', text: 'Tell me about a piece of work where your contribution made a meaningful difference. What did you personally do?', outline: ['A short statement of the challenge.', 'Your own decision or action, separate from the team’s.', 'The outcome you can support, and what you learned.'], criteria: ['Relevant evidence', 'Clear personal contribution', 'Supported outcome and reflection'] },
  { id: 'p-stakeholders', family: 'influence-disagreement', module: 'stakeholders', mode: 'practice', text: 'Describe a time a stakeholder disagreed with your recommendation. How did you understand their concerns and respond?', outline: ['The decision and why people disagreed.', 'What you learned from the other perspective.', 'Your response, the result, and any unresolved trade-off.'], criteria: ['Understanding other perspectives', 'Reasoned choice', 'Own contribution and outcome'] },
  { id: 'p-scenarios', family: 'priorities-triage', module: 'scenarios', mode: 'practice', text: 'You receive three urgent requests and cannot complete all of them. How would you decide what to do first?', outline: ['Clarify the impact, deadlines, and constraints.', 'Explain how you would compare the options.', 'Communicate the decision and review it when facts change.'], criteria: ['Useful clarifying questions', 'Prioritisation and trade-offs', 'Communication and follow-through'] },
  { id: 'p-gaps', family: 'experience-bridge', module: 'gaps', mode: 'practice', text: 'Choose a requirement you have not directly owned. How would you explain your relevant strengths and the support you would need?', outline: ['State the boundary honestly.', 'Give the closest real example without upgrading your role.', 'Describe your proposed approach and what you still need to learn.'], criteria: ['Honest experience boundary', 'Relevant adjacent evidence', 'Credible learning approach'] },
  { id: 'd-company', family: 'company-role-priority', module: 'company', mode: 'diagnostic', text: 'Based on what you know so far, what problem is this role there to solve? What would you need to verify?', criteria: ['Role understanding', 'Grounded reasoning', 'Acknowledged uncertainty'] },
  { id: 'd-stories', family: 'delivery-under-pressure', module: 'stories', mode: 'diagnostic', text: 'Tell me about a time you delivered something important under a constraint. What was yours to decide?', criteria: ['Specific example', 'Personal ownership', 'Outcome and learning'] },
  { id: 'd-stakeholders', family: 'stakeholder-listening', module: 'stakeholders', mode: 'diagnostic', text: 'How have you handled different stakeholder expectations? Use a concrete example.', criteria: ['Stakeholder understanding', 'Specific actions', 'Evidence of resolution'] },
  { id: 'd-scenarios', family: 'ambiguity-first-week', module: 'scenarios', mode: 'diagnostic', text: 'A project is important but its success measures are unclear. What would you do in the first week?', criteria: ['Clarification', 'Practical sequence', 'Success measures'] },
  { id: 'd-gaps', family: 'limits-help', module: 'gaps', mode: 'diagnostic', text: 'Which part of this role would stretch you most? How would you recognise when to ask for help?', criteria: ['Accurate self-reported limits', 'Adjacent strengths', 'Support and learning plan'] },
  { id: 'a-company', family: 'values-tension', module: 'company', mode: 'assessment', text: 'Choose a published company value. When could applying it involve a difficult trade-off, and how would you think that through?', criteria: ['Grounded company knowledge', 'Trade-off awareness', 'Reasoned application'] },
  { id: 'a-stories', family: 'setback-learning', module: 'stories', mode: 'assessment', text: 'Tell me about something that did not go as planned. What changed in your own approach afterwards?', criteria: ['Specific evidence', 'Accountability', 'Learning applied'] },
  { id: 'a-stakeholders', family: 'sponsor-new-evidence', module: 'stakeholders', mode: 'assessment', text: 'A sponsor rejects your recommendation two days before a deadline. Their objection may be valid. How would you proceed?', criteria: ['Listening and evidence', 'Options and trade-offs', 'Clear next steps'] },
  { id: 'a-scenarios', family: 'success-measure-conflict', module: 'scenarios', mode: 'assessment', text: 'A team meets its delivery target, but the people using the result say it is not helping. What would you investigate and change?', criteria: ['Problem diagnosis', 'Outcome focus', 'Reasoned follow-through'] },
  { id: 'a-gaps', family: 'new-tool-first-month', module: 'gaps', mode: 'assessment', text: 'You need to use a system you have never worked with. What would you do in your first month, and what would you avoid promising?', criteria: ['Honest limitations', 'Practical learning plan', 'Risk and expectation management'] }
];

export const SAMPLE = {
  version: 'browser-companion-1.0', sample: true,
  role: { title: 'Product Operations Lead', company: 'Example Labs', url: '', notes: 'FICTIONAL SAMPLE ROLE. Turn ambiguous priorities into clear decisions; work with stakeholders across functions; improve ways of working; measure outcomes; communicate progress and trade-offs. No live company or job posting is represented.', reviewed: false },
  theme: 'Turning ambiguous priorities into clear decisions, bringing stakeholders with you, and showing the impact of your work.',
  evidence: [
    { origin: 'fictional_sample', id: 's1', status: 'direct', claim: 'Coordinated the weekly planning process for a product team.', source: 'Fictional sample CV', boundary: 'Coordination, not ownership of the product strategy.' },
    { origin: 'fictional_sample', id: 's2', status: 'direct', claim: 'Brought customer feedback into a team review and documented the resulting decision.', source: 'Fictional sample CV', boundary: 'No commercial metric has been supplied.' },
    { origin: 'fictional_sample', id: 's3', status: 'direct', claim: 'Worked with two internal teams to clarify responsibilities on a rollout.', source: 'Fictional sample CV', boundary: 'Do not describe this as a global programme.' },
    { origin: 'fictional_sample', id: 's4', status: 'adjacent', claim: 'Supported a manager with prioritisation notes and follow-up actions.', source: 'Fictional sample CV', boundary: 'The manager owned the final priority decisions.' },
    { origin: 'fictional_sample', id: 's5', status: 'adjacent', claim: 'Contributed examples to an operations playbook.', source: 'Fictional sample CV', boundary: 'Do not claim sole authorship.' },
    { origin: 'fictional_sample', id: 's6', status: 'unknown', claim: 'Direct ownership of a cross-functional operating model has not been established.', source: 'Fictional sample requirement map', boundary: 'Ask for an example before deciding this is a gap.' }
  ],
  attempts: [], drafts: {}, exposed: [], mode: 'practice', questionId: 'p-company',
  preferences: { feedback: 'Brief and direct', answerLength: 'Around two minutes', comfort: '', delivery: false }
};

export function freshSample() { return structuredClone(SAMPLE); }
