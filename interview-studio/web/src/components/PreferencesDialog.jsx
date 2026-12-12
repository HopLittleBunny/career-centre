import React, {useState} from 'react';
import Dialog from './Dialog.jsx';

export default function PreferencesDialog({session,persist,onSave,onClose,onReset}) {
  const [preferences,setPreferences]=useState({...session.preferences}),[saving,setSaving]=useState(persist);
  const set=(key,value)=>setPreferences(old=>({...old,[key]:value}));
  return <Dialog open title="Make practice work for you" onClose={onClose}><form className="stack-form" onSubmit={e=>{e.preventDefault();onSave(preferences,saving);onClose();}}>
    <p>These preferences travel with your coaching packet. They do not change your experience or create a personality profile.</p>
    <div className="form-grid"><label>Feedback style<select value={preferences.feedback} onChange={e=>set('feedback',e.target.value)}><option>Brief and direct</option><option>Encouraging and detailed</option><option>Challenge me</option></select></label><label>Answer length<select value={preferences.answerLength} onChange={e=>set('answerLength',e.target.value)}><option>Around one minute</option><option>Around two minutes</option><option>Let the answer decide</option></select></label></div>
    <label>What would make practice easier? <span className="optional">(optional)</span><textarea value={preferences.comfort} onChange={e=>set('comfort',e.target.value)} maxLength={1000} rows={3} placeholder="e.g. One improvement at a time, with space to think."/></label>
    <label className="checkbox-label"><input type="checkbox" checked={preferences.delivery} onChange={e=>set('delivery',e.target.checked)}/><span>Include delivery coaching when I supply audio<span className="field-help">A written transcript alone cannot show pacing, tone or pauses.</span></span></label>
    <section className="privacy-section"><h3>Keep control of your session</h3><label className="checkbox-label"><input type="checkbox" checked={saving} onChange={e=>setSaving(e.target.checked)}/><span>Save text and preferences on this browser<span className="field-help">Optional. Includes role notes, CV text, evidence and answers. Anyone using this browser profile may be able to access them. Audio is never saved to browser storage.</span></span></label><p className="small muted">With saving off, your session lasts until you close or reload this tab. Export it to keep a copy. Recordings stay in memory; download any you want to keep.</p></section>
    <div className="dialog-actions"><button type="button" className="button quiet danger-text" onClick={()=>{if(onReset())onClose();}}>Reset to sample</button><button type="button" className="button quiet" onClick={onClose}>Cancel</button><button className="button primary">Save preferences</button></div>
  </form></Dialog>;
}
