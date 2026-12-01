/* TITAN Books boost2: reports (batch 2). Load after boost.js */
(function(){if(window.__boost2)return;window.__boost2=1;
const DAY=864e5;
const dnum=s=>Math.floor(new Date(s+'T00:00:00').getTime()/DAY);
// R1 receivables aging
window.agingReport=(asOf=today())=>{const b={'0-30':0,'31-60':0,'61-90':0,'90+':0};S.invoices.forEach(i=>{const due=invTotals(i).due;if(due<=0.009)return;const age=dnum(asOf)-dnum(i.date);const k=age<=30?'0-30':age<=60?'31-60':age<=90?'61-90':'90+';b[k]=r2(b[k]+due)});return b};
// R2 client statement
window.clientStatement=id=>{const c=S.clients.find(x=>x.id===id);if(!c)return null;const inv=S.invoices.filter(i=>i.client===id).sort((a,b)=>a.date.localeCompare(b.date));let tot=0,paid=0;const rows=inv.map(i=>{const t=invTotals(i);tot+=t.total;paid+=t.paid;return{no:i.no,date:i.date,total:t.total,paid:t.paid,due:t.due}});return{name:c.name,rows,total:r2(tot),paid:r2(paid),due:r2(tot-paid)}};
window.statementText=id=>{const s=clientStatement(id);if(!s)return '';return 'كشف حساب: '+s.name+'\n'+s.rows.map(r=>'#'+r.no+' '+r.date+' | '+EGP(r.total)+' | متبقي '+EGP(r.due)).join('\n')+'\nالإجمالي: '+EGP(s.total)+'\nالمدفوع: '+EGP(s.paid)+'\nالمتبقي: '+EGP(s.due)};
// R3 expenses by category
window.expByCat=(m)=>{const o={};S.expenses.filter(e=>!m||mon(e.date)===m).forEach(e=>o[e.cat]=r2((o[e.cat]||0)+ +e.amt));return o};
// R4 VAT collected for a month (invoices only)
window.vatForMonth=m=>r2(S.invoices.filter(i=>mon(i.date)===m).reduce((a,i)=>a+invTotals(i).vat,0));
// R5 low stock list + CSV
window.lowStock=()=>S.items.filter(x=>+x.qty<=+x.min);
window.csvLowStock=()=>toCSV(['الصنف','الكمية','الحد الأدنى'],lowStock().map(x=>[x.name,x.qty,x.min]));
// R6 margin per item
window.itemMargin=x=>{const p=+x.price||0,c=+x.cost||0;return p>0?Math.round((p-c)/p*1000)/10:null};
// R7 best sellers from POS
window.bestSellers=(n=5)=>{const m={};S.sales.filter(s=>!s.void).forEach(s=>s.lines.forEach(l=>{m[l.name]=(m[l.name]||0)+l.qty}));return Object.entries(m).map(([name,qty])=>({name,qty})).sort((a,b)=>b.qty-a.qty).slice(0,n)};
// R8 payment method breakdown
window.payBreakdown=(date)=>{const o={};S.sales.filter(s=>!s.void&&(!date||s.date===date)).forEach(s=>o[s.method]=r2((o[s.method]||0)+s.total));return o};
// R9 today's summary
window.todaySummary=()=>{const d=today();const s=S.sales.filter(x=>!x.void&&x.date===d);const e=S.expenses.filter(x=>x.date===d);return{sales:r2(s.reduce((a,x)=>a+x.total,0)),count:s.length,expenses:r2(e.reduce((a,x)=>a+ +x.amt,0))}};
// R10 inventory value
window.inventoryValue=()=>r2(S.items.reduce((a,x)=>a+Math.max(0,+x.qty)*(+x.cost||0),0));
// R11 Arabic-insensitive search (wraps gsearch)
const nrm=s=>String(s??'').replace(/[\u064B-\u065F\u0640]/g,'').replace(/[أإآ]/g,'ا').replace(/ة/g,'ه').replace(/ى/g,'ي').replace(/[٠-٩]/g,c=>'٠١٢٣٤٥٦٧٨٩'.indexOf(c)).toLowerCase();
window.gsearch=q=>{q=nrm(q).trim();if(!q)return[];const r=[];S.clients.forEach(c=>{if(nrm(c.name+' '+(c.phone||'')).includes(q))r.push({type:'client',label:c.name,go:'clients'})});S.invoices.forEach(i=>{if(nrm('#'+i.no+' '+clientName(i.client)).includes(q))r.push({type:'invoice',label:'فاتورة #'+i.no+' - '+clientName(i.client),go:'invoices',id:i.id})});S.items.forEach(x=>{if(nrm(x.name+' '+(x.barcode||'')).includes(q))r.push({type:'item',label:x.name,go:'stock'})});return r.slice(0,30)};
// R12 reports card on dashboard: aging + today
const _render=window.render;
window.render=function(){_render();if(view==='dash'&&!document.getElementById('agBox')){const a=agingReport();const tot=Object.values(a).reduce((x,y)=>x+y,0);if(tot>0){const d=document.createElement('div');d.id='agBox';d.className='card';d.style.marginTop='12px';d.innerHTML='<b>أعمار الديون</b><div class="tw"><table><tr>'+Object.keys(a).map(k=>'<th>'+k+' يوم</th>').join('')+'</tr><tr>'+Object.values(a).map(v=>'<td>'+EGP(v)+'</td>').join('')+'</tr></table></div>';document.getElementById('main').insertBefore(d,document.querySelector('#main .disc'))}}};
// R13 client statement WA share
window.waStatement=id=>window.open('https://wa.me/?text='+encodeURIComponent(statementText(id)),'_blank','noopener');
render();
})();
