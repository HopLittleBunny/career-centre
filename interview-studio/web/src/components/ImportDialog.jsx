import React, {useState} from 'react';
import Dialog from './Dialog.jsx';
import {readDocument} from '../lib/files.js';
import {safeUrl,validateImport,textValue} from '../lib/session.mjs';

export default function ImportDialog({open,onClose,onRole,onSession,currentSample}) {
  const [tab,setTab]=useState('role'),[title,setTitle]=useState(''),[company,setCompany]=useState(''),[url,setUrl]=useState(''),[notes,setNotes]=useState(''),[error,setError]=useState(''),[status,setStatus]=useState(''),[busy,setBusy]=useState(false),[imported,setImported]=useState(null);
  async function readRoleFile(event){
    const file=event.target.files?.[0];if(!file)return;
    setBusy(true);setError('');setStatus('Reading document…');
    try{const result=await readDocument(file);setNotes(result.text);setStatus(`${file.name}${result.pages?` · ${result.pages} pages`:''} · Review the extracted text below.`);}catch(err){setError(err.message);setStatus('');}finally{setBusy(false);event.target.value='';}
  }
  async function readSessionFile(event){
    const file=event.target.files?.[0];if(!file)return;
    setError('');setImported(null);setBusy(true);
    try{if(file.size>8*1024*1024)throw new Error('Choose an export smaller than 8 MB.');const value=validateImport(JSON.parse(await file.text()));setImported(value);setStatus(value.program?`Ready to load ${value.program.title} · ${value.program.modules.length} modules · ${value.program.questions.length} questions.`:`Ready to restore ${value.role.title} · ${value.attempts.length} saved answers. Audio is not included.`);}catch(err){setError(err instanceof SyntaxError?'This file is not valid JSON. Choose an Interview Studio session export.':err.message);setStatus('');}finally{setBusy(false);event.target.value='';}
  }
  function submit(event){
    event.preventDefault();setError('');
    try{
      if(tab==='session'){if(!imported)throw new Error('Choose a valid session export first.');onSession(imported);onClose();return;}
      const parsedUrl=safeUrl(url);
      if(!notes.trim()&&!parsedUrl)throw new Error('Add a posting link, paste the role text, or choose a document.');
      onRole({title:textValue(title.trim()||'Role to review',160),company:textValue(company.trim(),160),url:parsedUrl,notes:textValue(notes.trim()),reviewed:false});onClose();
    }catch(err){setError(err.message);}
  }
  return <Dialog open={open} title="Bring your interview into focus" onClose={onClose}>
    <div className="dialog-tabs" role="tablist" aria-label="Import type"><button type="button" role="tab" aria-selected={tab==='role'} className={tab==='role'?'selected':''} onClick={()=>{setTab('role');setError('');setStatus('');}}>Role description</button><button type="button" role="tab" aria-selected={tab==='session'} className={tab==='session'?'selected':''} onClick={()=>{setTab('session');setError('');setStatus('');}}>Programme or session</button></div>
    <form onSubmit={submit} className="stack-form">
      {tab==='role'?<>
        <p>Paste a posting or read the text from a PDF. Career Centre will review the role and create your tailored questions.</p>
        <div className="form-grid"><label>Role title<input value={title} onChange={e=>setTitle(e.target.value)} placeholder="e.g. Product Operations Lead" maxLength={160} autoFocus/></label><label>Company<input value={company} onChange={e=>setCompany(e.target.value)} placeholder="Company name" maxLength={160}/></label></div>
        <label>Posting link <span className="optional">(optional)</span><input value={url} onChange={e=>setUrl(e.target.value)} inputMode="url" placeholder="https://…" maxLength={3000}/><span className="field-help">Saved as a source link. This browser does not fetch or verify the page.</span></label>
        <label className="file-label">Read a PDF or text file<input type="file" accept=".pdf,.txt,.md,application/pdf,text/plain" onChange={readRoleFile} disabled={busy}/><span className="field-help">Up to 8 MB and 40 PDF pages. Scanned PDFs need OCR in Career Centre.</span></label>
        <label>Role text <span className="optional">(optional when a link is supplied)</span><textarea rows={7} value={notes} onChange={e=>setNotes(e.target.value)} maxLength={100000} placeholder="Paste the job description here, or review the extracted text."/></label>
        <p className="quiet-note">This replaces the role. Your CV text and candidate or edited evidence are kept; untouched fictional entries are removed. Role-specific drafts, saved answers and recordings are cleared. Evidence labels reset for review against the new role. Export first if you want to keep the current answers. The next questions will be general starters until Career Centre reviews your role.</p>
      </>:<><p>Load a tailored Interview Studio programme or restore a browser session. All imported answers remain awaiting review; an export does not establish an independent assessment.</p><label className="file-label">Programme or session JSON<input type="file" accept=".json,application/json" onChange={readSessionFile} disabled={busy}/></label><p className="quiet-note">Restoring replaces the current session. Audio files are downloaded separately and will not be restored.</p></>}
      {status&&<p className="form-status" role="status">{status}</p>}{error&&<p className="form-error" role="alert">{error}</p>}
      <div className="dialog-actions"><button type="button" className="button quiet" onClick={onClose}>Cancel</button><button className="button primary" disabled={busy||(tab==='session'&&!imported)}>{busy?'Reading…':tab==='session'?(imported?.program?'Load programme':'Restore session'):currentSample?'Use this role':'Replace role'}</button></div>
    </form>
  </Dialog>;
}
