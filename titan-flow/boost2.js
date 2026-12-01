'use strict';
/* TITAN Flow boost2 (batch 2). Load after boost.js */
(function(){if(window.__boost2)return;window.__boost2=1;
// G1 expose new condition operators in the node editor
Object.assign(OPS,{startswith:'يبدأ بـ',endswith:'ينتهي بـ','in':'ضمن قائمة (فاصلة)',gte:'أكبر من أو يساوي',lte:'أصغر من أو يساوي',icontains:'يحتوي (من غير حساسية)'});
// G2-G4 new templates
TEMPLATES.push(
 {id:'resto',title:'تأكيد حجز مطعم',sub:'حجوزات ← رسالة ← واتساب',make:()=>build('تأكيد حجز مطعم',[['trigger',40,30,{}],['data',40,150,{csv:'name,phone,date,people\nمحمد,01012345678,الجمعة 8 م,4\nنهى,01198765432,السبت 9 م,2'}],['message',40,330,{text:'أهلاً {{name|ضيفنا}}، تم تأكيد حجزك ليوم {{date}} لعدد {{people}}. في انتظارك.'}],['whatsapp',40,500,{phoneField:'phone',cc:'20'}]],[[0,'out',1],[1,'out',2],[2,'out',3]])},
 {id:'review',title:'طلب تقييم بعد الخدمة',sub:'عملاء ← رسالة شكر ← واتساب',make:()=>build('طلب تقييم',[['trigger',40,30,{}],['data',40,150,{csv:'name,phone\nمنى,01055550000\nأحمد,01044440000'}],['message',40,330,{text:'شكرًا {{name|عميلنا}} على زيارتك. رأيك يهمنا، ممكن تقيّمنا بكلمتين؟'}],['whatsapp',40,500,{phoneField:'phone',cc:'20'}]],[[0,'out',1],[1,'out',2],[2,'out',3]])},
 {id:'pay',title:'تذكير بمبلغ مستحق',sub:'مديونيات ← شرط المبلغ ← رسالة ← واتساب',make:()=>build('تذكير مستحقات',[['trigger',40,30,{}],['data',40,150,{csv:'name,phone,amount\nشركة النور,01012345678,1500\nمحل الأمل,01198765432,0'}],['condition',40,330,{field:'amount',op:'gt',value:'0'}],['message',40,520,{text:'السلام عليكم {{name}}، تذكير ودي بمبلغ {{amount}} جنيه مستحق. شكرًا لتعاونك.'}],['whatsapp',40,690,{phoneField:'phone',cc:'20'}]],[[0,'out',1],[1,'out',2],[2,'yes',3],[3,'out',4]])}
);
// G5 template variables not present in data headers
window.unknownVars=f=>{const heads=new Set();f.nodes.filter(n=>n.type==='data').forEach(n=>parseCSV((n.cfg||{}).csv).headers.forEach(h=>heads.add(h)));const bad=new Set();f.nodes.filter(n=>n.type==='message').forEach(n=>{String((n.cfg||{}).text).replace(/\{\{\s*([^}|]+?)\s*(?:\|[^}]*)?\}\}/g,(m,k)=>{if(!heads.has(k)&&!['today','index','total'].includes(k)&&!heads.has('message'))bad.add(k)})});return [...bad]};
// G6 validator includes unknown variables
const _vf=window.validateFlow;window.validateFlow=f=>{const w=_vf(f);unknownVars(f).forEach(k=>w.push('متغير غير موجود في البيانات: '+k));return w};
// G7 whatsapp link length
window.linkTooLong=(text)=>('https://wa.me/201000000000?text='+encodeURIComponent(text)).length>2000;
// G8 invalid phones in a data node
window.invalidPhones=(csv,field='phone',cc='20')=>parseCSV(csv).rows.map((r,i)=>({row:i+1,name:r.name||'',value:r[field]||''})).filter(x=>!normPhone(x.value,cc));
// G9 duplicate node
window.duplicateNode=id=>{const f=flow();const n=f.nodes.find(x=>x.id===id);if(!n||f.nodes.length>=200||n.type==='trigger')return null;snapshot();const c={id:uid(),type:n.type,x:Math.min(1420,n.x+30),y:Math.min(1700,n.y+60),cfg:JSON.parse(JSON.stringify(n.cfg))};f.nodes.push(c);save();render();return c};
// G10 stats line in results (adds a summary row on the log)
window.summaryLine=()=>{const s=runStats();return `الروابط: ${s.total} · اتفتح: ${s.done} · تحذيرات: ${s.warnings} · أخطاء: ${s.errors}`};
render();
})();
