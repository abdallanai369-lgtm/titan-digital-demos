'use strict';
/* TITAN Flow boost: tested improvements layered on app.js */
(function(){
const AR='٠١٢٣٤٥٦٧٨٩',FA='۰۱۲۳۴۵۶۷۸۹';
// F1 Arabic/Persian digits -> latin
window.latinDigits=s=>String(s??'').replace(/[٠-٩۰-۹]/g,c=>{let i=AR.indexOf(c);if(i<0)i=FA.indexOf(c);return String(i)});
// F2 normPhone accepts Arabic digits and +, spaces
const _np=window.normPhone;window.normPhone=(raw,cc)=>_np(latinDigits(raw),cc);
// F3 parseCSV strips BOM and Arabic digits in headers untouched; BOM only
const _pc=window.parseCSV;window.parseCSV=t=>_pc(String(t||'').replace(/^\ufeff/,''));
// F4 template default values {{name|صديقنا}}
const _rt=window.render_tpl;
window.render_tpl=(t,item,i,total)=>{const pre=String(t).replace(/\{\{\s*([^}|]+?)\s*\|\s*([^}]*?)\s*\}\}/g,(m,k,d)=>{const v=Object.prototype.hasOwnProperty.call(item,k)?String(item[k]??'').trim():'';return v?'{{'+k+'}}':d});return _rt(pre,item,i,total)};
// F5 extra condition operators
const _cond=window.cond;
window.cond=(item,c)=>{const v=String(item[c.field]??'').trim(),t=String(c.value??'').trim();
  switch(c.op){case 'startswith':return v.startsWith(t);case 'endswith':return v.endsWith(t);case 'in':return t.split(',').map(x=>x.trim()).includes(v);case 'gte':return parseFloat(v)>=parseFloat(t);case 'lte':return parseFloat(v)<=parseFloat(t);case 'icontains':return v.toLowerCase().includes(t.toLowerCase());}
  return _cond(item,c)};
// F6 dedupe rows by phone
window.dedupeByPhone=(rows,field='phone',cc='20')=>{const s=new Set();return rows.filter(r=>{const p=normPhone(r[field],cc)||('raw:'+r[field]);if(s.has(p))return false;s.add(p);return true})};
// F7 flow validator
window.validateFlow=f=>{const w=[];const N=f.nodes,E=f.edges;if(!N.some(n=>n.type==='trigger'))w.push('مفيش عقدة بداية');const linked=new Set();E.forEach(e=>{linked.add(e.from);linked.add(e.to)});N.forEach(n=>{if(N.length>1&&!linked.has(n.id))w.push('عقدة غير موصولة: '+TYPES[n.type].label)});
  const adj={};E.forEach(e=>(adj[e.from]=adj[e.from]||[]).push(e.to));const st={};let cyc=false;const dfs=u=>{st[u]=1;for(const v of adj[u]||[]){if(st[v]===1)cyc=true;else if(!st[v])dfs(v)}st[u]=2};N.forEach(n=>{if(!st[n.id])dfs(n.id)});if(cyc)w.push('فيه دايرة في الـ Flow');
  if(N.some(n=>n.type==='whatsapp')&&!N.some(n=>n.type==='message'))w.push('رابط واتساب من غير رسالة');
  N.forEach(n=>{if(n.type==='whatsapp'&&!E.some(e=>e.to===n.id))w.push('رابط واتساب مش جاي من أي عقدة')});return w};
// F8 clone flow
window.cloneFlow=()=>{const f=JSON.parse(JSON.stringify(flow()));const m={};f.nodes.forEach(n=>{const i=uid();m[n.id]=i;n.id=i});f.edges.forEach(e=>{e.id=uid();e.from=m[e.from];e.to=m[e.to]});f.id=uid();f.name=(f.name+' (نسخة)').slice(0,40);S.flows.push(f);S.cur=f.id;save();render();return f};
// F9 undo snapshots
const hist=[];window.snapshot=()=>{hist.push(JSON.stringify(flow()));if(hist.length>30)hist.shift()};
window.undo=()=>{if(!hist.length)return false;const f=JSON.parse(hist.pop());const i=S.flows.findIndex(x=>x.id===f.id);if(i<0)return false;S.flows[i]=f;save();render();return true};
// F10 results CSV
window.resultsCSV=()=>{const q=v=>{let s=String(v??'');if(/^[=+\-@\t\r]/.test(s))s="'"+s;return '"'+s.replace(/"/g,'""')+'"'};return '\ufeff'+[['الاسم','الرقم','الرابط','تم الفتح'],...lastRun.links.map(l=>[l.name,'+'+l.phone,l.link,l.done?'نعم':'لا'])].map(r=>r.map(q).join(',')).join('\r\n')};
// F11 results summary counts
window.runStats=()=>({total:lastRun.links.length,done:lastRun.links.filter(l=>l.done).length,warnings:lastRun.log.filter(x=>x.c==='w').length,errors:lastRun.log.filter(x=>x.c==='e').length});
// F12 Esc closes sheet; F13 Ctrl+Z undo; F14 sheet ARIA
document.addEventListener('keydown',e=>{if(e.key==='Escape')closeSheet();if((e.ctrlKey||e.metaKey)&&e.key==='z'){if(undo())e.preventDefault()}});
const sh=document.getElementById('sheet');sh.setAttribute('aria-modal','true');
// F15 header buttons aria-labels; F16 undo/validate/csv buttons in bar
const bar=document.getElementById('bar');
const mk=(id,txt,lab,fn)=>{const b=document.createElement('button');b.id=id;b.textContent=txt;b.setAttribute('aria-label',lab);b.onclick=fn;bar.appendChild(b);return b};
mk('btnUndo','↶','تراجع',()=>toast(undo()?'اتراجع':'مفيش حاجة للتراجع'));
mk('btnCheck','✔','فحص الـ Flow',()=>{const w=validateFlow(flow());toast(w.length?w[0]+(w.length>1?' (+'+(w.length-1)+')':''):'الـ Flow سليم')});
mk('btnCsv','⬇','تصدير النتائج',()=>{if(!lastRun.links.length)return toast('مفيش نتائج');const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([resultsCSV()],{type:'text/csv;charset=utf-8'}));a.download='titan-flow-results.csv';document.body.append(a);a.click();a.remove()});
$('#btnMenu').setAttribute('title','القائمة');
// F17 snapshot before destructive node operations: wrap addNode
const _an=window.addNode;if(typeof _an==='function')window.addNode=function(){snapshot();return _an.apply(this,arguments)};
// F18 pre-run validation warning in log
const _rf=window.runFlow;
window.runFlow=async function(){const w=validateFlow(flow());if(w.length)toast('تنبيه: '+w[0]);return _rf.apply(this,arguments)};
$('#btnRun').onclick=()=>{try{if('Notification' in window&&Notification.permission==='default')Notification.requestPermission()}catch(e){}window.runFlow()};
// F19 phone bar fits
const st=document.createElement('style');st.textContent='#bar{overflow-x:auto;flex-wrap:nowrap}#bar button{white-space:nowrap;flex:0 0 auto}#btnUndo,#btnCheck,#btnCsv{padding-inline:12px}';document.head.appendChild(st);
// F20 title shows flow name
const t0=render;window.render=function(){t0();document.title=(flow().name||'Flow')+' | TITAN Flow'};
render();
})();
