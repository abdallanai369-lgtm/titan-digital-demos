/* Meeadak boost: tested improvements */
(function(){
// M1 remove external font (privacy + works offline)
document.querySelectorAll('link[href*="fonts.googleapis.com"],link[href*="fonts.gstatic.com"]').forEach(l=>l.remove());
const fs=document.createElement('style');fs.textContent="body{font-family:Cairo,'Segoe UI',Tahoma,'Noto Naskh Arabic',system-ui,sans-serif}";document.head.appendChild(fs);
// M2 Arabic digits in phone numbers
window.latin=s=>String(s??'').replace(/[٠-٩]/g,c=>'٠١٢٣٤٥٦٧٨٩'.indexOf(c));
const _np=window.normPhone;window.normPhone=p=>_np(latin(p));
// M3 search
window.searchAppts=(q,list)=>{q=latin(q).trim().toLowerCase();const all=list||getAppts();if(!q)return all;return all.filter(a=>(a.name+' '+a.phone+' '+a.svc+' '+(a.note||'')).toLowerCase().includes(q))};
// M4 CSV
const cell=v=>{let s=String(v??'');if(/^[=+\-@\t\r]/.test(s))s="'"+s;return '"'+s.replace(/"/g,'""')+'"'};
window.apptsCSV=()=>'\ufeff'+[['الاسم','الموبايل','الخدمة','التاريخ','الساعة','الحالة','ملاحظات'],...getAppts().map(a=>[a.name,'+'+a.phone,a.svc,a.date,a.time,{up:'قادم',done:'تم',cancel:'ملغي'}[a.status]||a.status,a.note||''])].map(r=>r.map(cell).join(',')).join('\r\n');
window.exportAppts=()=>{const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([apptsCSV()],{type:'text/csv;charset=utf-8'}));a.download='mawaeed-'+todayStr()+'.csv';document.body.appendChild(a);a.click();a.remove()};
// M5 ICS
window.apptICS=id=>{const a=getAppts().find(x=>x.id===id);if(!a)return '';const d=(a.date+'T'+a.time).replace(/[-:]/g,'')+'00';const e=new Date(a.date+'T'+a.time);e.setHours(e.getHours()+1);const p=n=>String(n).padStart(2,'0');const end=''+e.getFullYear()+p(e.getMonth()+1)+p(e.getDate())+'T'+p(e.getHours())+p(e.getMinutes())+'00';const t=s=>String(s).replace(/[\\;,]/g,m=>'\\'+m).replace(/\n/g,'\\n');return ['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//Meeadak//AR','BEGIN:VEVENT','UID:'+a.id+'@meeadak','DTSTAMP:'+d,'DTSTART:'+d,'DTEND:'+end,'SUMMARY:'+t(a.svc+' - '+a.name),'DESCRIPTION:'+t(a.note||''),'END:VEVENT','END:VCALENDAR'].join('\r\n')};
// M6 reschedule
window.reschedule=(id,date,time)=>{if(!/^\d{4}-\d{2}-\d{2}$/.test(date)||!/^\d{2}:\d{2}$/.test(time))return false;const all=getAppts();const a=all.find(x=>x.id===id);if(!a)return false;a.date=date;a.time=time;a.reminded=false;a.status='up';setAppts(all);render();return true};
// M7 conflicts
window.conflicts=(date,time,ignoreId)=>getAppts().filter(a=>a.date===date&&a.time===time&&a.status==='up'&&a.id!==ignoreId);
// M8 tomorrow list
window.tomorrowList=()=>{const d=new Date();d.setDate(d.getDate()+1);const p=n=>String(n).padStart(2,'0');const k=d.getFullYear()+'-'+p(d.getMonth()+1)+'-'+p(d.getDate());return getAppts().filter(a=>a.date===k&&a.status==='up')};
// M9 stats
window.apptStats=()=>{const a=getAppts();const done=a.filter(x=>x.status==='done').length,can=a.filter(x=>x.status==='cancel').length;const fin=done+can;return{total:a.length,done,cancel:can,completionRate:fin?Math.round(done/fin*100):null}};
// M10 backup JSON
window.backupJSON=()=>JSON.stringify({app:'meeadak',v:1,appts:getAppts(),settings:getSettings()});
window.restoreJSON=t=>{let j;try{j=JSON.parse(t)}catch(e){return -1}if(!j||j.app!=='meeadak'||!Array.isArray(j.appts))return -1;const ok=j.appts.filter(a=>a&&typeof a.id==='string'&&typeof a.name==='string'&&/^\d{4}-\d{2}-\d{2}$/.test(a.date)&&/^\d{2}:\d{2}$/.test(a.time)&&/^20\d{9,10}$/.test(a.phone)).map(a=>({id:a.id.slice(0,20),name:a.name.slice(0,80),phone:a.phone,svc:String(a.svc||'').slice(0,80),date:a.date,time:a.time,note:String(a.note||'').slice(0,200),status:['up','done','cancel'].includes(a.status)?a.status:'up',reminded:!!a.reminded,createdAt:+a.createdAt||Date.now()}));const cur=getAppts();const ids=new Set(cur.map(x=>x.id));const add=ok.filter(x=>!ids.has(x.id));setAppts(cur.concat(add));render();return add.length};
// M11 stronger passwords on signup (6+) and M12 lockout after 5 failures
const _da=window.doAuth;let fails=0,lockUntil=0;
window.doAuth=async function(){const mode=document.getElementById('authBtn').dataset.mode||'login';const err=document.getElementById('authErr');
  if(Date.now()<lockUntil){err.textContent='محاولات كتير غلط. استنى '+Math.ceil((lockUntil-Date.now())/1000)+' ثانية';return}
  if(mode==='signup'&&document.getElementById('pass').value.length<6){err.textContent='كلمة السر لازم 6 حروف أو أكتر';return}
  await _da();
  if(mode==='login'&&/غلط/.test(err.textContent)){if(++fails>=5){lockUntil=Date.now()+30000;fails=0;err.textContent='محاولات كتير غلط. استنى 30 ثانية'}}else if(!err.textContent)fails=0};
// M13 Enter submits auth
['email','pass'].forEach(i=>document.getElementById(i).addEventListener('keydown',e=>{if(e.key==='Enter')doAuth()}));
// M14 Esc closes modals
document.addEventListener('keydown',e=>{if(e.key==='Escape'){document.getElementById('modal').classList.add('hidden');document.getElementById('setModal').classList.add('hidden')}});
// M15 idle auto-logout after 30 min
let last=Date.now();['click','keydown','touchstart'].forEach(ev=>addEventListener(ev,()=>last=Date.now(),{passive:true}));
window.idleExpired=(now=Date.now())=>me&&now-last>30*60000;
setInterval(()=>{if(idleExpired())logout()},60000);
// M16 search box + export button + tomorrow badge
const list=document.getElementById('list');const sb=document.createElement('input');sb.id='apptSearch';sb.type='search';sb.placeholder='بحث بالاسم أو الرقم أو الخدمة';sb.setAttribute('aria-label','بحث في المواعيد');sb.style.margin='8px 0';
list.parentNode.insertBefore(sb,list);
const _render=window.render;let q='';
window.render=function(){_render();if(q){const keep=searchAppts(q).map(a=>a.id);list.querySelectorAll('.appt').forEach(el=>{const m=/'([^']+)'/.exec(el.innerHTML.match(/openReminder\('[^']+'\)|delAppt\('[^']+'\)/)?.[0]||'');el.hidden=!(m&&keep.includes(m[1]))})}};
sb.addEventListener('input',()=>{q=sb.value;render()});
const ex=document.createElement('button');ex.id='btnExport';ex.className='b-done';ex.textContent='تصدير CSV';ex.onclick=exportAppts;list.parentNode.insertBefore(ex,sb);
// M17 reminder modal: copy button
const mw=document.getElementById('mWa');const cp=document.createElement('button');cp.id='mCopy';cp.className='b-done';cp.textContent='نسخ النص';cp.onclick=async()=>{try{await navigator.clipboard.writeText(document.getElementById('mText').value);cp.textContent='اتنسخ'}catch(e){document.getElementById('mText').select();cp.textContent='حدد النص وانسخه'}};mw.parentNode.appendChild(cp);
// M18 offline cache
if('serviceWorker' in navigator&&location.protocol.startsWith('http'))navigator.serviceWorker.register('sw.js').catch(()=>{});
document.title=document.title;
})();
