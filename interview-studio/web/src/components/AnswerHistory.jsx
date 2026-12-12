import React from 'react';
import {formatTime} from '../lib/session.mjs';
import {audioFilename} from './RecordingControls.jsx';

function dateLabel(value){const d=new Date(value);return Number.isNaN(d.getTime())?'Imported attempt':d.toLocaleString(undefined,{day:'numeric',month:'short',hour:'numeric',minute:'2-digit'});}

export default function AnswerHistory({attempts,allowReview,onCopy}) {
  if(!attempts.length)return null;
  return <section className="answer-history" aria-labelledby="history-heading"><h3 id="history-heading">Saved attempts <span className="muted">({attempts.length})</span></h3><p className="small muted">Saved answers stay unchanged. A retry creates a new attempt.</p>{[...attempts].reverse().map((attempt,index)=><details key={attempt.id} className="attempt-detail"><summary><span>Attempt {attempts.length-index}</span><span className="attempt-date">{dateLabel(attempt.createdAt)}</span><span className="review-status">Awaiting review</span></summary><div className="attempt-body"><p className="saved-answer">{attempt.answer}</p>{attempt.audio?.url&&<><audio controls src={attempt.audio.url} preload="metadata" aria-label={`Play saved attempt ${attempts.length-index}`}/><a className="text-button" href={attempt.audio.url} download={audioFilename(`interview-attempt-${attempts.length-index}`,attempt.audio.type)}>Download audio · {formatTime(attempt.duration)}</a></>}{!attempt.audio?.url&&attempt.duration&&<p className="small muted">Original recording: {formatTime(attempt.duration)}. Audio is not included in this imported session.</p>}{allowReview&&<button className="button secondary compact" onClick={()=>onCopy(attempt)}>Copy for coaching</button>}</div></details>)}</section>;
}
