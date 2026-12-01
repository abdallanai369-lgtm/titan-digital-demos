/* TITAN Books boost: small, tested improvements layered on the app */
(function(){
const CSVBOM='\ufeff';
// B1 CSV helper with injection-safe cells (prefix ' for =,+,-,@)
window.csvCell=v=>{let s=String(v??'');if(/^[=+\-@\t\r]/.test(s))s="'"+s;return '"'+s.replace(/"/g,'""')+'"'};
window.toCSV=(head,rows)=>CSVBOM+[head,...rows].map(r=>r.map(csvCell).join(',')).join('\r\n');
function dl(name,text){const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([text],{type:'text/csv;charset=utf-8'}));a.download=name;document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},500)}
// B2-B4 exports
window.csvInvoices=()=>toCSV(['رقم','العميل','التاريخ','الإجمالي','المدفوع','المتبقي','الحالة'],S.invoices.map(i=>{const t=invTotals(i);return[i.no,clientName(i.client),i.date,t.total,t.paid,t.due,status(i)[1]]}));
window.csvExpenses=()=>toCSV(['البند','التصنيف','التاريخ','المبلغ'],S.expenses.map(e=>[e.name,e.cat,e.date,e.amt]));
window.csvClients=()=>toCSV(['الاسم','الموبايل','العنوان','الرقم الضريبي'],S.clients.map(c=>[c.name,c.phone,c.addr,c.tax]));
window.exportCSV=k=>{const f={invoices:csvInvoices,expenses:csvExpenses,clients:csvClients}[k];dl('titan-books-'+k+'-'+today()+'.csv',f());localStorage.setItem('tb.lastExport',String(Date.now()));toast('تم تصدير الملف')};
// B5 toast
window.toast=m=>{let t=document.getElementById('tbToast');if(!t){t=document.createElement('div');t.id='tbToast';t.setAttribute('role','status');t.setAttribute('aria-live','polite');t.style.cssText='position:fixed;bottom:18px;inset-inline:0;margin:auto;width:max-content;max-width:90%;background:#131c30;border:1px solid #f5b942;color:#e8edf7;padding:9px 16px;border-radius:12px;z-index:50;opacity:0;transition:opacity .2s;pointer-events:none';document.body.appendChild(t)}t.textContent=m;t.style.opacity=1;clearTimeout(t._h);t._h=setTimeout(()=>t.style.opacity=0,2200)};
// B6 global search
window.gsearch=q=>{q=String(q||'').trim().toLowerCase();if(!q)return[];const r=[];S.clients.forEach(c=>{if((c.name+' '+(c.phone||'')).toLowerCase().includes(q))r.push({type:'client',label:c.name,go:'clients'})});S.invoices.forEach(i=>{if(('#'+i.no+' '+clientName(i.client)).toLowerCase().includes(q))r.push({type:'invoice',label:'فاتورة #'+i.no+' - '+clientName(i.client),go:'invoices',id:i.id})});S.items.forEach(x=>{if((x.name+' '+(x.barcode||'')).toLowerCase().includes(q))r.push({type:'item',label:x.name,go:'stock'})});return r.slice(0,30)};
window.openSearch=()=>{modal('<h2>بحث شامل</h2><input id="gs_q" placeholder="اسم عميل، رقم فاتورة، صنف..." aria-label="بحث" oninput="gsRender()"><div id="gs_r" style="margin-top:10px"></div>');setTimeout(()=>document.getElementById('gs_q')&&document.getElementById('gs_q').focus(),0)};
window.gsRender=()=>{const r=gsearch(document.getElementById('gs_q').value);document.getElementById('gs_r').innerHTML=r.length?r.map(x=>`<button class="btn s" style="display:block;width:100%;margin-bottom:6px;text-align:start" onclick="closeM();${x.id?`go('invoices');invView('${x.id}')`:`go('${x.go}')`}">${esc(x.label)}</button>`).join(''):'<p class="hint" style="color:var(--mut)">لا نتائج</p>'};
// B7 overdue
window.overdue=(days=30)=>{const lim=new Date();lim.setDate(lim.getDate()-days);const ls=lim.getFullYear()+'-'+String(lim.getMonth()+1).padStart(2,'0')+'-'+String(lim.getDate()).padStart(2,'0');return S.invoices.filter(i=>invTotals(i).due>0.009&&i.date<ls)};
// B8 top clients
window.topClients=(n=5)=>{const m={};S.invoices.forEach(i=>{m[i.client]=(m[i.client]||0)+invTotals(i).total});return Object.entries(m).map(([id,t])=>({name:clientName(id),total:r2(t)})).sort((a,b)=>b.total-a.total).slice(0,n)};
// B9 data integrity check
window.integrity=()=>{const p=[];const ids=new Set(S.clients.map(c=>c.id));S.invoices.forEach(i=>{if(i.client&&!ids.has(i.client))p.push('فاتورة #'+i.no+' بعميل محذوف');if(invTotals(i).due<-0.009)p.push('فاتورة #'+i.no+' مدفوعة أكتر من اللازم')});const nos=S.invoices.map(i=>i.no);if(new Set(nos).size!==nos.length)p.push('أرقام فواتير مكررة');S.items.forEach(x=>{if(x.qty<0)p.push('كمية سالبة: '+x.name)});return p};
// B10 duplicate invoice
window.dupInvoice=id=>{const i=S.invoices.find(x=>x.id===id);if(!i)return;draft={client:i.client,date:today(),vat:i.vat,discount:i.discount,lines:i.lines.map(l=>({...l,item:''})),paid:0,note:i.note||''};invDraft()};
// B11 whatsapp share text (no hard-coded number; user picks recipient in WhatsApp)
window.waText=id=>{const i=S.invoices.find(x=>x.id===id);const t=invTotals(i);return 'فاتورة #'+i.no+' من '+S.company.name+'\nالإجمالي: '+EGP(t.total)+'\nالمتبقي: '+EGP(t.due)};
window.waShare=id=>window.open('https://wa.me/?text='+encodeURIComponent(waText(id)),'_blank','noopener');
// B12 theme toggle
window.setTheme=t=>{document.documentElement.dataset.theme=t;localStorage.setItem('tb.theme',t);let s=document.getElementById('tbTheme');if(!s){s=document.createElement('style');s.id='tbTheme';document.head.appendChild(s)}s.textContent=t==='light'?':root{--bg:#f4f6fb;--card:#fff;--line:#d9e0ef;--tx:#17203a;--mut:#58627f}input,select,textarea{background:#fff!important}':''};
// B13 hash routing, B14 title
const MOD=Object.fromEntries(MODS.map(m=>[m[0],m[2]]));
const _render=render;
window.render=function(){_render();post()};
function post(){
  document.title=(MOD[view]||'')+' | TITAN Books';
  if(location.hash.slice(1)!==view)history.replaceState(null,'','#'+view);
  const n=document.getElementById('nav');n.setAttribute('role','navigation');n.setAttribute('aria-label','أقسام النظام');
  n.querySelectorAll('button').forEach(b=>{b.setAttribute('aria-current',b.classList.contains('on')?'page':'false')});
  // B15 contextual export buttons
  const bar=document.querySelector('#main .bar');const k={invoices:'invoices',expenses:'expenses',clients:'clients'}[view];
  if(bar&&k&&!bar.querySelector('[data-exp]')){const b=document.createElement('button');b.className='btn s';b.dataset.exp=k;b.textContent='⬇ CSV';b.onclick=()=>exportCSV(k);bar.appendChild(b)}
  // B16 overdue alert on dashboard
  if(view==='dash'){const o=overdue();if(o.length&&!document.getElementById('odBox')){const d=document.createElement('div');d.id='odBox';d.className='card';d.style.marginTop='12px';d.innerHTML='<b class="bad">فواتير متأخرة أكتر من 30 يوم: '+o.length+'</b><br>'+o.slice(0,5).map(i=>'#'+i.no+' '+esc(clientName(i.client))).join('، ');document.getElementById('main').insertBefore(d,document.querySelector('#main .disc'))}
    // B17 backup reminder
    const le=+localStorage.getItem('tb.lastExport')||0;if((S.invoices.length||S.expenses.length)&&Date.now()-le>7*864e5&&!document.getElementById('bkBox')){const d=document.createElement('div');d.id='bkBox';d.className='card';d.style.marginTop='12px';d.innerHTML='💾 آخر نسخة احتياطية قديمة. صدّر فواتيرك: <button class="btn s" onclick="exportCSV(\'invoices\')">تصدير الفواتير</button>';document.getElementById('main').insertBefore(d,document.querySelector('#main .disc'))}}
}
// B18 header controls (search, theme)
const hd=document.querySelector('header');
const sb=document.createElement('button');sb.className='btn s';sb.id='tbSearch';sb.textContent='🔍';sb.setAttribute('aria-label','بحث شامل');sb.onclick=openSearch;
const tb=document.createElement('button');tb.className='btn s';tb.id='tbThemeBtn';tb.textContent='🌓';tb.setAttribute('aria-label','تبديل الوضع');tb.onclick=()=>setTheme(document.documentElement.dataset.theme==='light'?'dark':'light');
hd.appendChild(sb);hd.appendChild(tb);
// B19 keyboard: Esc closes modal, Ctrl+K search, modal ARIA
document.addEventListener('keydown',e=>{if(e.key==='Escape')closeM();if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k'){e.preventDefault();openSearch()}});
const mb=document.getElementById('mbox');mb.setAttribute('role','dialog');mb.setAttribute('aria-modal','true');
// B20 online/offline indicator
function net(){let b=document.getElementById('tbNet');if(!b){b=document.createElement('span');b.id='tbNet';b.className='badge';hd.insertBefore(b,document.getElementById('coName'))}b.textContent=navigator.onLine?'متصل':'بدون إنترنت';}
addEventListener('online',net);addEventListener('offline',net);net();
// B21 nav responsive on phones: horizontal scroll bar
const st=document.createElement('style');st.textContent='@media(max-width:700px){.layout{flex-direction:column}nav{width:100%;display:flex;overflow-x:auto;border-inline-end:0;border-bottom:1px solid var(--line)}nav button{white-space:nowrap;width:auto}}@media print{nav,header,.bar,.disc{display:none!important}}';document.head.appendChild(st);
// B22 saved theme + initial hash
setTheme(localStorage.getItem('tb.theme')||'dark');
const h=location.hash.slice(1);if(h&&MOD[h])view=h;
addEventListener('hashchange',()=>{const v=location.hash.slice(1);if(MOD[v]&&v!==view){view=v;render()}});
render();
})();
