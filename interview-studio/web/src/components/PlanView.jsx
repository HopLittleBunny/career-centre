import React from 'react';
import {MODULES} from '../lib/data.js';

export function RoleLine({session}) {
  return <div className="role-line"><strong>{session.role.title}</strong>{session.role.company && <><span className="role-separator" aria-hidden="true">·</span><span>{session.role.company}</span></>}<span className="role-separator" aria-hidden="true">·</span><span>{session.sample?'Sample role':'Imported · awaiting coach review'}</span></div>;
}

export default function PlanView({session,onBegin,onModule}) {
  const counts=[['Direct matches',session.evidence.filter(e=>e.status==='direct').length],['Adjacent strengths',session.evidence.filter(e=>e.status==='adjacent').length],['Area'+(session.evidence.filter(e=>['unknown','gap'].includes(e.status)).length===1?'':'s')+' to explore',session.evidence.filter(e=>['unknown','gap'].includes(e.status)).length]];
  const max = Math.max(...counts.map(c=>c[1]),3)+1;
  return <>
    <RoleLine session={session}/>
    <section className="interview-intro" aria-labelledby="likely-heading"><h2 id="likely-heading">{session.sample?'What this interview is likely to explore':'Build a plan around your role'}</h2><p>{session.theme}</p><div className="button-row"><button className="button secondary" onClick={()=>onBegin('diagnostic')}>Assess me first</button><button className="button primary" onClick={()=>onBegin('practice')}>Start preparing</button></div></section>
    <div className="plan-columns"><section className="module-section" aria-labelledby="path-heading"><h2 id="path-heading">A focused path to prepare</h2><ol className="module-list">{MODULES.map((module,index)=><li key={module.id}><button className="module-button" onClick={()=>onModule(module.id)}><span className="module-number">{index+1}</span><span className="module-copy"><strong>{module.title}</strong><span>{module.description}</span></span><span className="module-duration">{module.minutes} min</span></button></li>)}</ol></section>
    <aside className="starting-point" aria-labelledby="starting-heading"><h2 id="starting-heading">Your starting point</h2><div className="evidence-summary">{counts.map(([label,count])=><div className="summary-row" key={label}><strong className="summary-count">{count}</strong><div><span>{label}</span><span className="summary-track" aria-hidden="true"><span style={{width:`${count/max*100}%`}}/></span></div></div>)}</div>{!session.sample&&<p className="small muted">These are your evidence labels, not an automated match score.</p>}<section className="remember"><h2>One thing to remember</h2><p>Practice scores show progress. Readiness comes from fresh, unassisted answers.</p></section></aside></div>
  </>;
}
