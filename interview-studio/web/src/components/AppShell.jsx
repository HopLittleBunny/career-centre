import React from 'react';
import Icon from './Icon.jsx';

const NAV = [['plan','Preparation plan'],['evidence','Your evidence'],['studio','Practice studio'],['readiness','Readiness']];

export default function AppShell({view,onNavigate,onPreferences,onImport,onExport,header,children,sample,persist,notice,onDismiss,busy=false}) {
  return <div className="app-shell">
    <a className="skip-link" href="#main-content">Skip to content</a>
    <aside className="sidebar">
      <div className="brand"><span>Interview Studio</span><span className="brand-parent">Career Centre</span></div>
      <nav aria-label="Interview preparation">{NAV.map(([id,label])=><button key={id} className={`nav-item ${view===id?'active':''}`} aria-current={view===id?'page':undefined} disabled={busy} onClick={()=>onNavigate(id)}><Icon name={id}/><span>{label}</span></button>)}</nav>
      <div className="sidebar-bottom"><button className="preferences-link" disabled={busy} onClick={onPreferences}><Icon name="settings" size={18}/>Preferences & privacy</button><p>Your experience. Your words.</p></div>
    </aside>
    <main id="main-content" className={`main-content view-${view}`} tabIndex="-1" aria-busy={busy}>
      <header className="page-header"><div><h1>{header.title}</h1><p>{header.subtitle}</p></div><div className="header-actions"><button className="button secondary" disabled={busy} onClick={onImport}>Import role or programme</button><button className="button secondary" disabled={busy} onClick={onExport}>Export session</button></div></header>
      {notice && <div className={`notice ${notice.kind==='error'?'notice-error':''}`} role="status"><span>{notice.text}</span><button className="icon-button" onClick={onDismiss} aria-label="Dismiss message"><Icon name="close" size={18}/></button></div>}
      {children}
      {!busy&&<footer className="capability-footer"><p>Record, replay and write here. Bring your answers to Career Centre for AI feedback.</p><p>{sample?'Fictional sample role · ':''}{persist?'Text saving is on for this browser.':'Text stays in this tab unless you choose to save it.'} Audio stays in memory and is exported separately.</p></footer>}
    </main>
  </div>;
}
