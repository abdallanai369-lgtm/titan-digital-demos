(function(){
var C=window.CLINIC,$=function(s){return document.querySelector(s)};
var I={
 tooth:'<path d="M7.5 3C5 3 3.5 5 3.5 7.5c0 2 1 3 1.5 5 .5 2.5.5 8 2.5 8 1.8 0 1.5-5 3-5s1.2 5 3 5c2 0 2-5.5 2.5-8 .5-2 1.5-3 1.5-5C17.5 5 16 3 13.5 3c-1.5 0-2 .8-3 .8S9 3 7.5 3z"/>',
 implant:'<path d="M8 3h8l-1 5H9zM9.5 8l.7 3M14.5 8l-.7 3M9 11h6M9.5 14h5M10 17h4M11 20h2"/>',
 braces:'<rect x="3" y="9" width="5" height="6" rx="1.5"/><rect x="9.5" y="9" width="5" height="6" rx="1.5"/><rect x="16" y="9" width="5" height="6" rx="1.5"/><path d="M3 12h18"/>',
 spark:'<path d="M12 3l2 6 6 2-6 2-2 6-2-6-6-2 6-2z"/>',
 kid:'<circle cx="12" cy="9" r="5"/><path d="M9.5 8.5h.01M14.5 8.5h.01M9.5 11.5c1.5 1.5 3.5 1.5 5 0M5 21c1-4 4-5 7-5s6 1 7 5"/>',
 bolt:'<path d="M13 2L5 14h6l-1 8 8-12h-6z"/>',
 wrench:'<path d="M14.5 6.5a4 4 0 105 5l-3 .5-2.5-2.5.5-3zM14 10L4 20"/>',
 oil:'<path d="M12 3s6 6.5 6 11a6 6 0 01-12 0c0-4.5 6-11 6-11z"/>',
 brake:'<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3"/><path d="M12 4v2M12 18v2M4 12h2M18 12h2"/>',
 chip:'<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>',
 snow:'<path d="M12 2v20M3.5 7l17 10M3.5 17l17-10"/>',
 truck:'<path d="M2 16V6h11v10M13 9h4l4 4v3h-2M2 16h2M8 16h8"/><circle cx="6.5" cy="17" r="2"/><circle cx="17.5" cy="17" r="2"/>',
 check:'<path d="M5 12.5l4.5 4.500L19 7"/>'
};
var TOOTH='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7.5 2.5C4.5 2.5 3 5 3 7.5c0 2 1 3.2 1.5 5.2.5 2.3.6 8.8 3 8.8 2 0 1.8-5 4.5-5s2.5 5 4.5 5c2.4 0 2.5-6.5 3-8.8.5-2 1.5-3.2 1.5-5.2 0-2.5-1.5-5-4.5-5-1.8 0-2.8 1-4.5 1s-2.7-1-4.5-1z"/></svg>';
var CAR='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 11l1.6-4.500A2 2 0 018.5 5h7a2 2 0 011.9 1.500L19 11h1a1 1 0 011 1v4a1 1 0 01-1 1h-1.200a2.3 2.3 0 01-4.6 0H9.800a2.3 2.3 0 01-4.6 0H4a1 1 0 01-1-1v-4a1 1 0 011-1zm2.2 0h9.600l-1.1-3.200a.6.6 0 00-.6-.4H8.900a.6.6 0 00-.6.400z"/></svg>';
var MARK=C.type==="auto"?CAR:TOOTH;
function wa(t){return "https://wa.me/"+C.whatsapp+"?text="+encodeURIComponent(t)}
function all(s,f){document.querySelectorAll(s).forEach(f)}
document.title=C.name+" | نموذج مقترح من TITAN Digital";
all("[data-name]",function(e){e.textContent=C.name});
all("[data-tagline]",function(e){e.textContent=C.tagline});
all("[data-address]",function(e){e.textContent=C.address});
all("[data-pill]",function(e){e.textContent=C.pill});
all("[data-heroline]",function(e){e.textContent=C.heroline});
all("[data-lead]",function(e){e.textContent=C.lead});
all("[data-svclabel]",function(e){e.textContent=C.svclabel});
all("[data-wa]",function(e){e.href=wa("مرحبًا TITAN Digital، أرسل لكم من نموذج "+C.name+" المقترح.")});
all("[data-dir]",function(e){e.href=C.directions});
all("[data-logo]",function(e){e.innerHTML=MARK});
all("[data-hero-art]",function(e){e.innerHTML=MARK.replace('<svg','<svg class="big"')});
function ic(k){return '<svg viewBox="0 0 24 24" aria-hidden="true">'+(I[k]||I.check)+'</svg>'}
$("#services-grid").innerHTML=C.services.map(function(s){return '<article class="card"><div class="ico">'+ic(s.icon)+'</div><h3>'+s.title+'</h3><p>'+s.text+'</p></article>'}).join("");
$("#steps").innerHTML=C.steps.map(function(s,i){return '<article class="card"><div class="ico" style="font-weight:800;color:var(--primary);font-size:22px">'+(i+1)+'</div><h3>'+s[0]+'</h3><p>'+s[1]+'</p></article>'}).join("");
var ck='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7"/></svg>';
$("#why-grid").innerHTML=C.why.map(function(w){return '<div class="why"><div class="tick">'+ck+'</div><div><h3>'+w[0]+'</h3><p>'+w[1]+'</p></div></div>'}).join("");
$("#service").innerHTML='<option value="">اختر</option>'+C.services.map(function(s){return '<option>'+s.title+'</option>'}).join("");
var d=new Date(),p=function(n){return String(n).padStart(2,"0")};
$("#date").min=d.getFullYear()+"-"+p(d.getMonth()+1)+"-"+p(d.getDate());
var form=$("#bookForm");
function setErr(el,msg){var f=el.closest(".f");f.classList.toggle("has-err",!!msg);el.classList.toggle("bad",!!msg);f.querySelector(".err").textContent=msg||"";el.setAttribute("aria-invalid",!!msg)}
form.addEventListener("submit",function(e){
 e.preventDefault();
 var n=$("#fname"),ph=$("#fphone"),s=$("#service"),dt=$("#date"),tm=$("#time");
 var digits=ph.value.replace(/[٠-٩]/g,function(c){return c.charCodeAt(0)-1632}).replace(/\D/g,"");
 setErr(n,n.value.trim().length<2?"من فضلك اكتب اسمك":"");
 setErr(ph,!/^(01[0125]\d{8}|\d{8,12})$/.test(digits)?"اكتب رقم موبايل صحيح (مثال: 01012345678)":"");
 setErr(s,!s.value?"اختر من القائمة":"");
 setErr(dt,!dt.value?"اختر التاريخ المناسب":"");
 setErr(tm,!tm.value?"اختر الوقت المناسب":"");
 if(form.querySelector(".has-err")){form.querySelector(".has-err input,.has-err select").focus();return}
 var msg="طلب حجز من نموذج "+C.name+" المقترح:\nالاسم: "+n.value.trim()+"\nالموبايل: "+digits+"\n"+C.svclabel+": "+s.value+"\nالتاريخ: "+dt.value+"\nالوقت: "+tm.options[tm.selectedIndex].text;
 var url=wa(msg);
 $("#waLink").href=url;
 $("#sumText").textContent=n.value.trim()+" - "+s.value+" - "+dt.value;
 form.querySelector(".fields").style.display="none";
 $("#ok").classList.add("show");$("#ok").focus();
 window.open(url,"_blank","noopener");
});
$("#again").addEventListener("click",function(){form.reset();form.querySelector(".fields").style.display="";$("#ok").classList.remove("show")});
})();
