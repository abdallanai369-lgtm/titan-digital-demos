/* TITAN Hub boost: tested improvements */
(function(){
// H1 Arabic-insensitive normalization
window.normAr=s=>String(s??'').replace(/[\u064B-\u065F\u0670\u0640]/g,'').replace(/[أإآٱ]/g,'ا').replace(/ة/g,'ه').replace(/ى/g,'ي').replace(/[٠-٩]/g,c=>'٠١٢٣٤٥٦٧٨٩'.indexOf(c)).toLowerCase().trim();
window.matchTitle=(title,q)=>{q=normAr(q);return !q||normAr(title).includes(q)};
// H2 pins
const PK='titanhub.pins';
window.getPins=()=>{try{const p=JSON.parse(localStorage.getItem(PK));return Array.isArray(p)?p.filter(x=>typeof x==='string'):[]}catch(e){return[]}};
window.togglePin=id=>{const p=getPins();const i=p.indexOf(id);i<0?p.push(id):p.splice(i,1);localStorage.setItem(PK,JSON.stringify(p));render();return i<0};
// H3 remembered sector
const SK='titanhub.sec';
// H4 safe CSV
window.csvSafe=v=>{let s=String(v??'');if(/^[=+\-@\t\r]/.test(s))s="'"+s;return '"'+s.replace(/"/g,'""')+'"'};
window.historyCSV=rows=>'\ufeff'+['time,automation,message'].concat(rows.map(h=>[h.ts,h.title,h.text].map(csvSafe).join(','))).join('\r\n');
window.exportCsv=async function(){if(!API.local){location.href='api/history.csv';return}const h=(await call('/api/history')).j;const u=URL.createObjectURL(new Blob([historyCSV(h)],{type:'text/csv;charset=utf-8'}));const a=document.createElement('a');a.href=u;a.download='titan-hub-history.csv';document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(u),500)};
// H5 batch helpers
window.dedupeBatch=text=>{const seen=new Set(),out=[];let dup=0;String(text).split('\n').forEach(l=>{const t=l.trim();if(!t)return;const p=normAr(t.split(/\t|,|،/)[0]).replace(/\D/g,'').replace(/^(0020|20)/,'').replace(/^0/,'');if(p&&seen.has(p)){dup++;return}p&&seen.add(p);out.push(t)});return{text:out.join('\n'),dup,count:out.length}};
// render wrapper: Arabic-insensitive search, pins, counter, empty state, aria
const _render=window.render;
window.render=function(){
  const qi=document.getElementById('q');const q=qi.value;qi.value='';
  try{_render()}finally{qi.value=q}
  const grid=document.getElementById('grid');const pins=getPins();
  const cards=[...grid.querySelectorAll('.card')];
  let shown=0;
  cards.forEach(c=>{const t=c.querySelector('h3').textContent;
    const btn=[...c.querySelectorAll('button')].find(b=>b.getAttribute('onclick')&&/openRun\(/.test(b.getAttribute('onclick')));
    const m=btn&&/openRun\(['"]?(\w+)['"]?\)/.exec(btn.getAttribute('onclick'));const id=m&&m[1];
    const a=id&&D.automations.find(x=>x.id===id);const ok=matchTitle(t,q)||!!(a&&(matchTitle(D.sectors[a.sector]||'',q)||(a.fields||[]).some(f=>matchTitle(f.label,q))));c.hidden=!ok;if(ok)shown++;
    if(id&&!c.querySelector('.pin')){const p=document.createElement('button');p.className='pin g';p.type='button';p.dataset.id=id;p.textContent=pins.includes(id)?'★':'☆';p.setAttribute('aria-label',pins.includes(id)?'إلغاء التثبيت':'تثبيت');p.setAttribute('aria-pressed',pins.includes(id));p.onclick=()=>togglePin(id);c.querySelector('.row').appendChild(p);c.dataset.id=id;if(pins.includes(id))c.dataset.pinned='1'}});
  cards.filter(c=>c.dataset.pinned).reverse().forEach(c=>grid.prepend(c));
  let e=document.getElementById('emptyMsg');if(!e){e=document.createElement('div');e.id='emptyMsg';e.className='empty';e.setAttribute('role','status');grid.after(e)}
  e.textContent=shown?shown+' أتمتة':'مفيش نتائج. جرّب كلمة تانية.';
  document.querySelectorAll('#tabs button').forEach(b=>b.setAttribute('aria-pressed',b.classList.contains('on')));
  try{localStorage.setItem(SK,sec)}catch(e){}
};
// keyboard: / focuses search, Ctrl+Enter runs
document.addEventListener('keydown',e=>{const t=e.target.tagName;if(e.key==='/'&&t!=='INPUT'&&t!=='TEXTAREA'){e.preventDefault();document.getElementById('q').focus()}
  if((e.ctrlKey||e.metaKey)&&e.key==='Enter'&&document.getElementById('dlg').open){const b=document.getElementById('rb');if(!b.disabled)b.click()}});
// aria/meta
const tt=document.getElementById('toast');tt.setAttribute('role','status');tt.setAttribute('aria-live','polite');
document.getElementById('dlg').setAttribute('aria-labelledby','dt');document.getElementById('bd').setAttribute('aria-labelledby','bt');
const mk=(n,c)=>{const m=document.createElement('meta');m.name=n;m.content=c;document.head.appendChild(m)};mk('description','لوحة أتمتة واتساب للأنشطة المصرية. ديمو يعمل في المتصفح.');mk('theme-color','#0d1117');
const st=document.createElement('style');st.textContent='.card[hidden]{display:none}.pin{padding:2px 8px;font-size:16px}button:focus-visible,.sw:focus-visible{outline:3px solid #f5c542;outline-offset:2px}';document.head.appendChild(st);
// restore tab, then re-render once data exists
window.__hubBoostReady=(async()=>{const wait=()=>new Promise(r=>{const i=setInterval(()=>{if(typeof D!=='undefined'&&D&&D.automations){clearInterval(i);r()}},50)});await wait();const s=localStorage.getItem(SK);if(s&&(s==='all'||D.sectors[s]))sec=s;render()})();
})();
