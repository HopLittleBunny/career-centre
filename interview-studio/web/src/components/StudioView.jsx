import React, {useEffect,useState} from 'react';
import {getQuestions,getModules} from '../lib/session.mjs';
import {RoleLine} from './PlanView.jsx';
import Icon from './Icon.jsx';
import RecordingControls from './RecordingControls.jsx';
import AnswerHistory from './AnswerHistory.jsx';

export const CAREER_CENTRE_URL='https://chatgpt.com/plugins/plugins_6a565bb471908191a969cffc4aa6296f';
const MODE_LABELS={practice:'Coached preparation',diagnostic:'Initial assessment',assessment:'Assessment capture'};

export default function StudioView({session,question,onMode,onQuestion,onDraft,onSave,recorder,clip,onRecord,onClearClip,onCopy,notify,onReadiness}) {
  const [reviewed,setReviewed]=useState(false),[speaking,setSpeaking]=useState(false),[assistance,setAssistance]=useState('unknown');
  const allQuestions=getQuestions(session),modules=getModules(session);
  const questions=allQuestions.filter(q=>q.mode===session.mode), index=questions.findIndex(q=>q.id===question.id), answer=session.drafts[question.id]||'';
  const ownAttempts=session.attempts.filter(a=>a.questionId===question.id);
  const completed=questions.filter(q=>session.attempts.some(a=>a.questionId===q.id&&a.mode===session.mode)).length;
  const complete=completed===questions.length, isPractice=session.mode==='practice', allowReview=isPractice||complete;
  const latest=ownAttempts.at(-1), sameAudio=clip?latest?.audio?.url===clip.url:!latest?.audio;
  const unchanged=latest?.transcriptReviewed===true&&latest?.answer===answer.trim()&&sameAudio&&latest?.assistance===assistance;
  useEffect(()=>{setReviewed(false);window.speechSynthesis?.cancel();setSpeaking(false);},[question.id]);
  useEffect(()=>{setReviewed(false);},[clip?.url]);
  useEffect(()=>{setAssistance('unknown');},[question.id,answer,clip?.url]);
  useEffect(()=>()=>window.speechSynthesis?.cancel(),[]);
  function readQuestion(){
    if(speaking){window.speechSynthesis?.cancel();setSpeaking(false);return;}
    if(!window.speechSynthesis||!window.SpeechSynthesisUtterance){notify('Your browser cannot read the question aloud. The full text is above.','error');return;}
    const utterance=new SpeechSynthesisUtterance(question.text);utterance.rate=1;utterance.onend=()=>setSpeaking(false);utterance.onerror=event=>{setSpeaking(false);if(!['canceled','interrupted'].includes(event.error))notify('The question could not be read aloud. You can continue with the written question.','error');};setSpeaking(true);window.speechSynthesis.cancel();window.speechSynthesis.speak(utterance);
  }
  function save(event){event.preventDefault();if(!answer.trim()||!reviewed||recorder.busy||unchanged)return;onSave(question,answer.trim(),clip,assistance);}
  return <>
    <RoleLine session={session}/>
    <div className="studio-toolbar"><label>Practice mode<select value={session.mode} onChange={e=>onMode(e.target.value)}>{Object.entries(MODE_LABELS).filter(([mode])=>allQuestions.some(q=>q.mode===mode)).map(([value,label])=><option key={value} value={value}>{label}</option>)}</select></label><p>{isPractice?'Use the outline, then ask Career Centre to review your answer.':`${completed} of ${questions.length} answers captured. Coaching stays hidden until the set is complete.`}</p></div>
    {!session.sample&&!session.program&&<p className="quiet-note">These are general starter questions. Your imported role has not been analysed here; ask Career Centre to confirm a role-specific plan.</p>}
    <div className={`studio-columns ${isPractice?'':'assessment-layout'}`}><div className="answer-workspace"><section className="question-section" aria-labelledby="question-heading"><div className="question-meta"><span>Question {index+1} of {questions.length}</span><span>{modules.find(m=>m.id===question.module)?.title}</span></div><h2 id="question-heading">{question.text}</h2>{question.targetSeconds&&<p className="small muted">Suggested answer length: about {question.targetSeconds} seconds. Take thinking time when you need it.</p>}<button className="text-button read-question" onClick={readQuestion} disabled={recorder.busy}><Icon name={speaking?'stop':'volume'} size={19}/>{speaking?'Stop reading':'Read question aloud'}</button></section>
      <RecordingControls recorder={recorder} clip={clip} onRecord={()=>{window.speechSynthesis?.cancel();setSpeaking(false);onRecord(question.id);}} onClear={onClearClip}/>
      <form className="answer-form" onSubmit={save}><label htmlFor="answer-text">Your written answer or reviewed transcript</label><textarea id="answer-text" value={answer} onChange={e=>{onDraft(question.id,e.target.value);setReviewed(false);}} maxLength={20000} rows={8} placeholder="Answer in your own words. You can type, paste a transcript, or use your device’s dictation."/><div className="answer-caption"><span>Nothing is scored automatically here.</span><span>{answer.length.toLocaleString()} / 20,000</span></div><label className="standalone-label">Help used for this answer<select value={assistance} onChange={e=>setAssistance(e.target.value)}><option value="unknown">Not specified</option><option value="none">No hints or outside help</option><option value="coached">Coaching, notes or AI help</option></select><span className="field-help">This is your declaration, not proof of an independent attempt.</span></label><label className="checkbox-label"><input type="checkbox" checked={reviewed} onChange={e=>setReviewed(e.target.checked)}/><span>{clip?'I have checked this text against this recording and confirm they match.':'I have checked this text and want it used for review.'}</span></label><div className="button-row"><button className="button primary" disabled={!answer.trim()||!reviewed||recorder.busy||unchanged}>{unchanged?'Answer saved':ownAttempts.length?'Save new attempt':'Save answer'}</button>{allowReview&&latest&&<button type="button" className="button secondary" onClick={()=>onCopy(latest)}>Copy for coaching</button>}</div></form>
      {latest&&<p className="saved-confirmation" role="status"><Icon name="check" size={18}/>Your saved answer is awaiting Career Centre review.</p>}
      <div className="question-navigation"><button className="button quiet" onClick={()=>onQuestion(questions[index-1].id)} disabled={index===0}>Previous question</button>{index<questions.length-1?<button className="button secondary" onClick={()=>onQuestion(questions[index+1].id)}>{ownAttempts.length?'Next question':'Skip for now'}</button>:<button className="button secondary" onClick={onReadiness}>Review session</button>}</div>
      <AnswerHistory attempts={ownAttempts} allowReview={allowReview} onCopy={onCopy}/>
    </div>
    <aside className="practice-rail">{isPractice?<><h3>A useful shape for your answer</h3><ol className="outline-list">{(question.outline||[]).map((item,i)=><li key={i}>{item}</li>)}</ol><section className="rail-section"><h3>What your coach will look for</h3><ul className="criteria-list">{question.criteria.map(criterion=><li key={criterion}>{criterion}</li>)}</ul></section>{question.evidenceIds?.length>0&&<section className="rail-section"><h3>Your relevant evidence</h3><ul className="criteria-list">{question.evidenceIds.map(id=>{const item=session.evidence.find(e=>e.id===id);return item?<li key={id}>{item.claim}<span className="field-help">{item.boundary}</span></li>:null;})}</ul></section>}<section className="rail-section"><h3>Keep it yours</h3><p>Use facts you can support. An honest adjacent example is more useful than overstating your role.</p></section></>:<><h3>{complete?'Your answers are captured':'Give your own answer'}</h3><p>{complete?'You can now take the full set to Career Centre for feedback. Capturing the set alone does not establish readiness.':'There are no hints or example answers in this mode. You can pause, skip a question, or change to coached preparation.'}</p><ol className="capture-list">{questions.map((q,i)=><li key={q.id}><span className={session.attempts.some(a=>a.questionId===q.id)?'capture-complete':''}>{session.attempts.some(a=>a.questionId===q.id)?<Icon name="check" size={15}/>:i+1}</span>{modules.find(m=>m.id===q.module)?.title}</li>)}</ol>{complete&&<button className="button secondary" onClick={onReadiness}>Prepare review packet</button>}</>}
      <section className="rail-section coach-connection"><h3>Continue with your coach</h3><p>Copy a saved answer or export the session, then bring it into Career Centre.</p><a className="button secondary" href={CAREER_CENTRE_URL} target="_blank" rel="noreferrer">Open Career Centre</a><p className="field-help">Opens a new tab. Your data is not sent automatically.</p></section>
    </aside></div>
  </>;
}
