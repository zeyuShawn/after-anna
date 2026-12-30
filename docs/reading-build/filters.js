"use strict";
const byId=id=>document.getElementById(id);
const norm=v=>(v||"").trim().toLowerCase();
function feeMatches(fee,choice) {
  if(!choice)return true;
  if(choice==="paid")return fee.includes("付费")||fee.includes("订阅");
  return fee.includes(choice);
}
function tableFilter(){
  const body=byId("status-rows"); if(!body)return;
  const q=norm(byId("status-q").value), kind=byId("status-kind").value, flag=byId("status-filter").value, category=byId("status-category").value;
  const rows=[...body.querySelectorAll("tr")]; let n=0;
  for(const row of rows){
    row.hidden=!(row.dataset.query.includes(q)&&(!kind||(kind==="history"?row.dataset.kind!=="public":row.dataset.kind===kind))&&(!flag||row.dataset.status===flag)&&(!category||row.dataset.category===category));
    if(!row.hidden)n++;
  }
  const order=byId("status-sort").value;
  rows.sort((a,b)=>order==="name"?a.dataset.name.localeCompare(b.dataset.name,"zh"):order==="state"?a.dataset.status.localeCompare(b.dataset.status)||Number(a.dataset.order)-Number(b.dataset.order):Number(a.dataset.order)-Number(b.dataset.order));
  rows.forEach(row=>body.appendChild(row));
  byId("status-shown").textContent=n+" 项监测记录";byId("status-empty").hidden=n!==0;
}
for(const id of ["status-q","status-kind","status-filter","status-category","status-sort"]){const el=byId(id);if(el)el.addEventListener(id==="status-q"?"input":"change",tableFilter)}
function catalogFilter(){
  const body=byId("sources"); if(!body)return;
  const q=norm(byId("q").value), st=byId("filter").value, group=byId("category").value, fee=byId("fee").value, format=byId("format").value;
  let n=0, nh=0;for(const el of body.querySelectorAll(".source")){
    const categoryMatch=!group || (group==="history-all" ? el.dataset.kind==="history" : group===el.dataset.category);
    el.hidden=!(el.dataset.query.includes(q)&&(!st||st===el.dataset.status)&&categoryMatch&&feeMatches(el.dataset.fee,fee)&&(!format||el.dataset.format.includes(format)));
    if(!el.hidden){n++;if(el.dataset.kind==="history")nh++;}
  }
  const heading=byId("historical-observations");if(heading)heading.hidden=nh===0;
  byId("shown").textContent=n+" 项目录记录";byId("empty").hidden=n!==0;
  document.querySelectorAll("[data-category-button]").forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.categoryButton===group)));
}
for(const id of ["q","filter","category","fee","format"]){const el=byId(id);if(el)el.addEventListener(id==="q"?"input":"change",catalogFilter)}
document.querySelectorAll("[data-category-button]").forEach(b=>b.addEventListener("click",()=>{byId("category").value=b.dataset.categoryButton;catalogFilter()}));
const incoming=new URLSearchParams(location.search).get("category");if(byId("category")&&incoming&&[...byId("category").options].some(o=>o.value===incoming)){byId("category").value=incoming;catalogFilter()}
document.querySelectorAll("[data-offline-category]").forEach(a=>a.addEventListener("click",()=>{if(byId("category")){byId("category").value=a.dataset.offlineCategory;catalogFilter()}}));
function revealAnchoredRecord(){
  let id;try{id=decodeURIComponent(location.hash.slice(1));}catch(e){return;}const target=byId(id);
  if(target&&target.dataset.kind==="history"&&target.closest("#sources")&&target.hidden){
    for(const id of ["q","filter","category","fee","format"])if(byId(id))byId(id).value="";
    catalogFilter();target.scrollIntoView();
  }
  if(target&&target.closest("#status-rows")&&target.hidden){
    for(const id of ["status-q","status-kind","status-category","status-filter","status-sort"])if(byId(id))byId(id).value="";
    tableFilter();target.scrollIntoView();
  }
}
if(location.hash)revealAnchoredRecord();
if(typeof window!=="undefined")window.addEventListener("hashchange",revealAnchoredRecord);
document.querySelectorAll("[data-story-filter]").forEach(b=>b.addEventListener("click",()=>{
  document.querySelectorAll("[data-story-filter]").forEach(x=>x.setAttribute("aria-pressed",String(x===b)));
  document.querySelectorAll(".story").forEach(x=>x.hidden=!!b.dataset.storyFilter&&x.dataset.kind!==b.dataset.storyFilter);
}));
if(document.body.dataset.page==="index"){
 const previous={"#status":"status.html","#legacy":"status.html","#save":"save-anna.html","#news":"community.html","#example":"about.html#example","#method":"about.html#method"};
 if(previous[location.hash])location.replace(previous[location.hash]);
}
