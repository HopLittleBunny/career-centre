import React, {useState} from 'react';
import Dialog from './Dialog.jsx';
import Icon from './Icon.jsx';
import {readDocument} from '../lib/files.js';
import {RoleLine} from './PlanView.jsx';

const LABELS={direct:'Direct evidence',adjacent:'Adjacent evidence',gap:'Known gap',unknown:'To explore'};

function EvidenceEditor({item,onClose,onSave}) {
  const [claim,setClaim]=useState(item.claim||''),[source,setSource]=useState(item.source||''),[boundary,setBoundary]=useState(item.boundary||''),[status,setStatus]=useState(item.status||'unknown');
  function submit(event){event.preventDefault();if(!claim.trim()||!source.trim())return;onSave({...item,claim:claim.trim(),source:source.trim(),boundary:boundary.trim(),status});onClose();}
  return <Dialog open title={item.id?'Edit your evidence':'Add a piece of evidence'} onClose={onClose}><form className="stack-form" onSubmit={submit}>
    <p>Record what you actually did. Your label describes the relationship to the role; it is not independent verification.</p>
    <label>Experience or requirement<textarea value={claim} onChange={e=>setClaim(e.target.value)} rows={4} maxLength={4000} required autoFocus placeholder="What happened, and what was your own contribution?"/></label>
    <div className="form-grid"><label>Relationship to the role<select value={status} onChange={e=>setStatus(e.target.value)}>{Object.entries(LABELS).map(([value,label])=><option key={value} value={value}>{label}</option>)}</select></label><label>Source<input value={source} onChange={e=>setSource(e.target.value)} maxLength={1000} required placeholder="CV page 2, or your own confirmation"/></label></div>
    <label>What must stay accurate<textarea value={boundary} onChange={e=>setBoundary(e.target.value)} rows={3} maxLength={2000} placeholder="e.g. I coordinated the rollout; my manager owned the budget."/><span className="field-help">Keep limits, shared ownership and uncertain numbers visible.</span></label>
    <div className="dialog-actions"><button type="button" className="button quiet" onClick={onClose}>Cancel</button><button className="button primary">Save evidence</button></div>
  </form></Dialog>;
}

export default function EvidenceView({session,onSaveEvidence,onRemoveEvidence,onCV,notify}) {
  const [editing,setEditing]=useState(null),[busy,setBusy]=useState(false);
  async function importCV(event){const file=event.target.files?.[0];if(!file)return;setBusy(true);try{const result=await readDocument(file);onCV({name:file.name,text:result.text});notify('CV text added. Check the extraction, then add your evidence manually.');}catch(error){notify(error.message,'error');}finally{setBusy(false);event.target.value='';}}
  return <>
    <RoleLine session={session}/>
    <section className="evidence-section"><div className="section-heading"><div><h2>Experience you can stand behind</h2><p>Keep the contribution, the source and the limits together.</p></div><button className="button primary" onClick={()=>setEditing({})}><Icon name="plus" size={18}/>Add evidence</button></div>
      {session.sample&&<p className="quiet-note">This sample-role session may include fictional examples alongside your own additions or edits. Importing your role keeps your CV and candidate or edited evidence; untouched fictional entries are removed.</p>}
      {session.evidence.length?<div className="evidence-list">{session.evidence.map(item=><article className="evidence-item" key={item.id}><div className="evidence-item-main"><span className={`relationship relationship-${item.status}`}>{LABELS[item.status]}</span><h3>{item.claim}</h3><p className="source-line">Source: {item.source}</p>{item.origin==='edited_sample_needs_confirmation'&&<p className="quiet-note">Edited from a fictional sample. Confirm the experience and replace its fictional source before using it as candidate evidence.</p>}{item.boundary&&<p className="claim-boundary"><strong>Keep accurate:</strong> {item.boundary}</p>}</div><div className="evidence-item-actions"><button className="text-button" onClick={()=>setEditing(item)} aria-label={`Edit evidence: ${item.claim}`}>Edit</button><button className="text-button danger-text" onClick={()=>onRemoveEvidence(item.id)} aria-label={`Remove evidence: ${item.claim}`}>Remove</button></div></article>)}</div>:<div className="empty-state"><h3>Your evidence starts here</h3><p>Add a real example, an adjacent strength or a requirement you need to explore. Nothing is inferred from your CV automatically in this companion.</p><button className="button secondary" onClick={()=>setEditing({})}>Add your first example</button></div>}
    </section>
    <section className="cv-section" aria-labelledby="cv-heading"><div className="section-heading"><div><h2 id="cv-heading">Optional CV source</h2><p>Bring the original text with your review packet. It stays separate from confirmed claims.</p></div></div><div className="cv-import-row"><label className="file-label">Read a PDF or text CV<input type="file" accept=".pdf,.txt,.md,application/pdf,text/plain" onChange={importCV} disabled={busy}/></label>{session.cvSource?.text&&<button className="button quiet" onClick={()=>onCV({name:'',text:''})}>Clear CV text</button>}</div>{busy&&<p role="status">Reading the CV…</p>}<label className="standalone-label">CV text {session.cvSource?.name&&<span className="optional">· {session.cvSource.name}</span>}<textarea value={session.cvSource?.text||''} onChange={e=>onCV({name:session.cvSource?.name||'Pasted CV text',text:e.target.value})} maxLength={100000} rows={6} placeholder="Paste your CV text here, or use the file control above."/></label><p className="small muted">Review text order and numbers after extraction. Add evidence above yourself; Career Centre can help check it against the role.</p></section>
    {editing&&<EvidenceEditor item={editing} onClose={()=>setEditing(null)} onSave={onSaveEvidence}/>}
  </>;
}
