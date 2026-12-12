import pdfWorker from 'pdfjs-dist/build/pdf.worker.min.mjs?url';
export async function readDocument(file) {
  if (!file) throw new Error('Choose a file first.');
  if (file.size > 8 * 1024 * 1024) throw new Error('Choose a file smaller than 8 MB.');
  if (/\.(txt|md)$/i.test(file.name)) {
    const text=await file.text();
    if(text.length>100000)throw new Error('This document contains too much text. Use the relevant pages or a shorter excerpt.');
    return {text,pages:null};
  }
  if (!/\.pdf$/i.test(file.name)) throw new Error('Use a PDF, TXT or Markdown file. DOCX files can be read in your Career Centre conversation.');
  const data = new Uint8Array(await file.arrayBuffer());
  if (new TextDecoder().decode(data.slice(0,5)) !== '%PDF-') throw new Error('This file does not contain a readable PDF header.');
  const pdfjs = await import('pdfjs-dist');
  pdfjs.GlobalWorkerOptions.workerSrc = pdfWorker;
  const loading = pdfjs.getDocument({data,isEvalSupported:false,useSystemFonts:true});
  let pdf;
  try {
    pdf = await loading.promise;
    if (pdf.numPages > 40) throw new Error('Use a document with 40 pages or fewer.');
    const pages=[];
    for(let p=1;p<=pdf.numPages;p++) {
      const page=await pdf.getPage(p), content=await page.getTextContent();
      pages.push(`[Page ${p}]\n`+content.items.map(i=>i.str+(i.hasEOL?'\n':' ')).join(''));
    }
    const text=pages.join('\n\n');
    if(text.replace(/\[Page \d+\]/g,'').trim().length<40) throw new Error('This looks like a scanned or image-only PDF. Upload it to Career Centre for supported OCR, or paste the text here.');
    if(text.length>100000) throw new Error('This document contains too much text. Use the job-description pages only.');
    return {text,pages:pdf.numPages};
  } finally { if(pdf) await pdf.destroy(); else await loading.destroy(); }
}
