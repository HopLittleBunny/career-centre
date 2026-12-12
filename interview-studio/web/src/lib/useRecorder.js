import {useState,useRef,useEffect} from 'react';
export function useRecorder() {
  const [status,setStatus]=useState('idle'),[error,setError]=useState(''),[recording,setRecording]=useState(null),[elapsed,setElapsed]=useState(0);
  const recorder=useRef(null),stream=useRef(null),chunks=useRef([]),started=useRef(0),accumulated=useRef(0),alive=useRef(true),url=useRef(null);
  function cleanupStream(target=stream.current){target?.getTracks().forEach(t=>t.stop());if(stream.current===target)stream.current=null;}
  function stop(){if(recorder.current&&recorder.current.state!=='inactive'){if(recorder.current.state==='recording')accumulated.current+=performance.now()-started.current;recorder.current.stop();setStatus('processing');}}
  async function start(){
    if(!navigator.mediaDevices?.getUserMedia||!window.MediaRecorder){setError('Recording is unavailable in this browser. You can type your answer or use your device’s dictation.');return;}
    if(url.current){URL.revokeObjectURL(url.current);url.current=null;}
    setError('');setStatus('requesting');
    try {
      const media=await navigator.mediaDevices.getUserMedia({audio:true});
      if(!alive.current){media.getTracks().forEach(t=>t.stop());return;}
      stream.current=media;chunks.current=[];accumulated.current=0;setElapsed(0);
      const mime=['audio/webm;codecs=opus','audio/mp4','audio/ogg;codecs=opus'].find(t=>MediaRecorder.isTypeSupported(t));
      const rec=new MediaRecorder(media,mime?{mimeType:mime}:undefined);recorder.current=rec;let failed=false;const capturedChunks=[];
      rec.ondataavailable=e=>{if(e.data.size)capturedChunks.push(e.data);};
      rec.onerror=()=>{failed=true;cleanupStream(media);if(recorder.current!==rec)return;setStatus('idle');setError('Recording failed. No new clip was saved. Your typed answer and previously saved clips are still here.');};
      rec.onstop=async()=>{
        cleanupStream(media);if(recorder.current!==rec||!alive.current||failed)return;
        const blob=new Blob(capturedChunks,{type:rec.mimeType||'audio/webm'});const duration=accumulated.current/1000;
        if(!blob.size||duration<=0){setStatus('idle');setError('The recording was empty. Please try again, or continue with a written answer.');return;}
        let hash=null;try{hash=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',await blob.arrayBuffer()))).map(v=>v.toString(16).padStart(2,'0')).join('');}catch{}
        if(alive.current&&recorder.current===rec){const audioUrl=URL.createObjectURL(blob);url.current=audioUrl;setRecording({url:audioUrl,blob,duration,hash,type:blob.type});setElapsed(duration);setStatus('ready');}
      };
      setRecording(null);rec.start(1000);started.current=performance.now();setStatus('recording');
    } catch(err){cleanupStream();setStatus('idle');setError(err.name==='NotAllowedError'?'Microphone permission was not granted. You can continue with a written answer.':'The microphone could not be opened. Check that another app is not using it, or continue in text.');}
  }
  function pause(){const r=recorder.current;if(r?.state==='recording'){accumulated.current+=performance.now()-started.current;r.pause();setStatus('paused');}else if(r?.state==='paused'){started.current=performance.now();r.resume();setStatus('recording');}}
  function reset({keepRecordingUrl=false}={}){if(url.current&&!keepRecordingUrl)URL.revokeObjectURL(url.current);url.current=null;setRecording(null);setElapsed(0);setStatus('idle');setError('');}
  useEffect(()=>{alive.current=true;return()=>{alive.current=false;if(recorder.current?.state!=='inactive')recorder.current?.stop();cleanupStream();};},[]);
  useEffect(()=>{if(status!=='recording')return;const t=setInterval(()=>{const s=(accumulated.current+performance.now()-started.current)/1000;setElapsed(s);if(s>=300)stop();},250);return()=>clearInterval(t);},[status]);
  return {status,error,recording,elapsed,start,stop,pause,reset,busy:['requesting','recording','paused','processing'].includes(status)};
}
