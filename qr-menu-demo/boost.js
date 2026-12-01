/* QR menu boost: tested improvements */
(function(){
// Q1 normalize URL: add https:// to bare domains, reject other schemes
window.normalizeUrl=raw=>{raw=String(raw||'').trim();if(!raw)return null;if(!/^[a-z][a-z0-9+.-]*:/i.test(raw)){if(/\s/.test(raw)||!raw.includes('.'))return null;raw='https://'+raw}try{const u=new URL(raw);return ['http:','https:'].includes(u.protocol)?u.href:null}catch(e){return null}};
// Q2 safe filename from place name
window.safeName=s=>(String(s||'').trim().replace(/[^\w\u0600-\u06FF]+/g,'-').replace(/^-+|-+$/g,'').slice(0,40))||'qr-menu';
// Q3 generate with level
window.buildQr=(url,level)=>{level=['L','M','Q','H'].includes(level)?level:'M';const q=qrcode(0,level);q.addData(url);q.make();return{png:q.createDataURL(8,16),svg:q.createSvgTag(8,16),modules:q.getModuleCount()}};
// Q4 URL length guard
window.urlTooLong=u=>u.length>800;
// UI: level selector, copy, svg download, print, https hint
const btn=document.getElementById('makeqr');const nb=btn.cloneNode(true);btn.replaceWith(nb);
const lv=document.createElement('select');lv.id='qrlevel';lv.setAttribute('aria-label','مستوى تصحيح الأخطاء');[['M','متوسط (افتراضي)'],['L','منخفض (QR أصغر)'],['Q','عالي'],['H','أعلى (يتحمل تلف)']].forEach(([v,t])=>{const o=document.createElement('option');o.value=v;o.textContent=t;lv.appendChild(o)});
nb.parentNode.insertBefore(lv,nb);
const box=document.getElementById('qrbox');box.setAttribute('aria-live','polite');
function make(){
 const input=document.getElementById('pageurl');const u=normalizeUrl(input.value);
 if(!u){box.textContent='اكتب رابطًا صحيحًا مثل https://example.com بعد نشر الموقع.';return null}
 if(urlTooLong(u)){box.textContent='الرابط طويل جدًا لـ QR واضح. استخدم رابطًا أقصر.';return null}
 input.value=u;const r=buildQr(u,lv.value);
 const img=document.createElement('img');img.id='qr';img.alt='QR للرابط';img.width=300;img.height=300;img.style.imageRendering='pixelated';img.src=r.png;
 box.replaceChildren(img);
 const cap=document.createElement('div');cap.id='qrcap';cap.dir='ltr';cap.style.cssText='font-size:12px;color:#555;margin-top:6px;word-break:break-all';cap.textContent=u;box.appendChild(cap);
 if(u.startsWith('http:')){const w=document.createElement('div');w.id='qrwarn';w.className='hint';w.textContent='الرابط بدون https. بعض الهواتف بتحذّر قبل فتحه.';box.appendChild(w)}
 const nm=safeName(document.getElementById('place').value);
 const mk=(id,t,fn)=>{const b=document.createElement('button');b.id=id;b.type='button';b.textContent=t;b.style.marginInlineEnd='8px';b.onclick=fn;box.appendChild(b)};
 mk('qrpng','حفظ PNG',()=>{const a=document.createElement('a');a.href=r.png;a.download=nm+'.png';document.body.appendChild(a);a.click();a.remove()});
 mk('qrsvg','حفظ SVG',()=>{const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([r.svg],{type:'image/svg+xml'}));a.download=nm+'.svg';document.body.appendChild(a);a.click();setTimeout(()=>URL.revokeObjectURL(a.href),500);a.remove()});
 mk('qrcopy','نسخ الرابط',async()=>{try{await navigator.clipboard.writeText(u)}catch(e){}});
 mk('qrprint','طباعة',()=>window.print());
 return r;
}
nb.addEventListener('click',make);
document.getElementById('pageurl').addEventListener('keydown',e=>{if(e.key==='Enter')make()});
window.__makeQr=make;
const st=document.createElement('style');st.textContent='@media print{body>*:not(main){display:none}main{display:block}main>section:first-child>*:not(.qrwrap){display:none}main>section:last-child{display:none}.qrwrap button,.qrwrap select{display:none}}button:focus-visible,input:focus-visible,select:focus-visible{outline:3px solid #8a641b;outline-offset:2px}';document.head.appendChild(st);
// Q5 PDF/image preview: remember last used place name
const pl=document.getElementById('place');try{const s=localStorage.getItem('qrm.place');if(s&&!pl.value){pl.value=s;pl.dispatchEvent(new Event('input'))}}catch(e){}
pl.addEventListener('input',()=>{try{localStorage.setItem('qrm.place',pl.value.slice(0,80))}catch(e){}});
})();
