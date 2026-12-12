import React, {useEffect, useRef} from 'react';
import Icon from './Icon.jsx';

export default function Dialog({open, title, onClose, children, className=''}) {
  const ref = useRef(null);
  useEffect(() => {
    if (!open || !ref.current) return;
    const previous = document.activeElement;
    const dialog = ref.current;
    dialog.showModal();
    return () => { if (dialog.open) dialog.close(); previous?.focus?.(); };
  }, [open]);
  if (!open) return null;
  return <dialog ref={ref} className={`dialog ${className}`} aria-labelledby="dialog-title" onCancel={onClose} onClick={e=>{if(e.target===ref.current)onClose();}}>
    <div className="dialog-header"><h2 id="dialog-title">{title}</h2><button className="icon-button" onClick={onClose} aria-label="Close dialog"><Icon name="close"/></button></div>
    {children}
  </dialog>;
}
