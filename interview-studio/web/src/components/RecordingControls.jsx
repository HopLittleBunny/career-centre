import React from 'react';
import Icon from './Icon.jsx';
import {formatTime} from '../lib/session.mjs';

export function audioFilename(prefix,type='') { return `${prefix}.${type.includes('mp4')?'m4a':type.includes('ogg')?'ogg':'webm'}`; }

export default function RecordingControls({recorder,clip,onRecord,onClear}) {
  const active=['recording','paused'].includes(recorder.status);
  const labels={idle:clip?'Recording ready':'Microphone off',requesting:'Waiting for microphone permission',recording:'Recording your answer',paused:'Recording paused',processing:'Preparing your recording',ready:'Recording ready'};
  return <section className="recording-section" aria-label="Record your answer">
    <div className="recording-status"><span className={`recording-dot ${recorder.status==='recording'?'is-recording':''}`} aria-hidden="true"/><span role="status">{labels[recorder.status]}</span><span className="recording-time" aria-label={`${Math.floor((active?recorder.elapsed:clip?.duration||0)/60)} minutes ${Math.floor((active?recorder.elapsed:clip?.duration||0)%60)} seconds`}>{formatTime(active||recorder.status==='processing'?recorder.elapsed:clip?.duration)}</span></div>
    <div className="button-row recording-buttons">{active?<><button className="button secondary" onClick={recorder.pause}><Icon name={recorder.status==='paused'?'studio':'pause'} size={19}/>{recorder.status==='paused'?'Resume':'Pause'}</button><button className="button primary" onClick={recorder.stop}><Icon name="stop" size={18}/>Finish recording</button></>:<button className="button primary" onClick={onRecord} disabled={recorder.busy}><Icon name="mic" size={19}/>{recorder.status==='requesting'?'Opening microphone…':recorder.status==='processing'?'Preparing recording…':clip?'Record again':'Record your answer'}</button>}</div>
    <p className="field-help">Recording starts only when you choose it. Maximum five minutes. Audio stays in this tab.</p>
    {recorder.error&&<p className="form-error" role="alert">{recorder.error}</p>}
    {clip&&!active&&<div className="recording-playback"><audio controls src={clip.url} preload="metadata" aria-label="Play your current recording"/><div className="playback-actions"><a className="text-button" href={clip.url} download={audioFilename('interview-answer',clip.type)}>Download recording</a><button className="text-button" onClick={onClear}>Clear this recording</button></div><p className="field-help">There is no automatic transcription in this companion. Type or paste the answer you want reviewed below.</p></div>}
  </section>;
}
