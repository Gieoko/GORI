"use strict";
const el=id=>document.getElementById(id);
const states={queued:"대기",claimed:"진행 중",done:"결과 도착",cancelled:"취소"};
let token="", me="", current="", parentJob=null;
const leases=new Map();
function notify(text){el("notice").textContent=text}
async function api(op,data={}){
  const res=await fetch("/exchange",{method:"POST",headers:{
    Authorization:"Bearer "+token,"Content-Type":"application/json"
  },body:JSON.stringify({op,...data})});
  const result=await res.json();
  if(!res.ok)throw new Error(res.status===401?"참여 코드를 확인하세요.":"작업 상태와 입력 내용을 확인하세요.");
  return result;
}
function run(fn){return async e=>{
  e?.preventDefault();
  const btn=e?.submitter||e?.currentTarget;
  if(btn)btn.disabled=true;
  notify("");
  try{await fn()}catch(error){notify(error.message)}
  finally{if(btn)btn.disabled=false}
}}
function node(tag,text,root=el("detail")){
  const n=document.createElement(tag);n.textContent=text;root.append(n);return n
}
function action(label,fn){node("button",label).onclick=run(fn)}
async function refresh(){
  const data=await api("list");
  me=data.me;el("identity").textContent=me;
  const last=el("peer").value;
  el("peer").replaceChildren(...data.peers.map(p=>new Option(p,p)));
  if(data.peers.includes(last))el("peer").value=last;
  el("jobs").replaceChildren();
  if(!data.jobs.length)node("p","아직 작업이 없어요.",el("jobs"));
  for(const j of data.jobs){
    const b=node("button",states[j.state]+" · "+j.sender+" → "+j.recipient+"\n"+j.preview,el("jobs"));
    b.className="job"+(j.id===current?" active":"");
    b.onclick=run(async()=>{current=j.id;await refresh();el("detail").scrollIntoView({block:"nearest"})});
  }
  if(current)await show(current);
}
async function show(id){
  const j=await api("get",{id});
  if(id!==current)return;
  el("detail").replaceChildren();
  node("small",states[j.state]+" · "+j.sender+" → "+j.recipient);
  node("h2","요청");node("pre",j.task);
  node("p","작업 ID "+id);
  if(j.result){
    node("h2","결과 · "+j.model);node("pre",j.result);
    node("p","제출자가 표시한 모델입니다. 전달 전에 내용을 확인하세요.");
    action("다음 작업에 인용",()=>{
      if(el("task").value&&!confirm("작성 중인 요청을 바꿀까요?"))return;
      el("task").value="다음 자료를 검토해 주세요.\n\n"+j.result;
      parentJob=id;el("task").focus();
      if(el("task").value.length>12000)notify("12,000자 이내로 줄여주세요.");
    });
  }
  if(j.sender===me&&["queued","claimed"].includes(j.state))
    action("작업 취소",async()=>{await api("cancel",{id});await refresh()});
  if(j.recipient===me&&j.state==="queued"){
    node("p","AI로 처리하려면 이 ID를 개인 AI에 전달하세요. 직접 답할 때만 아래 버튼을 누르세요.");
    action("직접 답하기",async()=>{leases.set(id,(await api("claim",{id})).lease);await refresh()});
  }
  if(j.state==="claimed"&&leases.has(id)){
    node("p",new Date(j.until*1000).toLocaleTimeString()+"까지 제출하세요. 새로고침하면 작성 내용이 사라집니다.");
    const result=node("textarea","");result.maxLength=12000;result.placeholder="답변과 사용한 AI를 적어주세요.";
    action("결과 보내기",async()=>{
      await api("finish",{id,lease:leases.get(id),result:result.value,model:"manual"});
      leases.delete(id);await refresh()
    });
    action("작업 반납",async()=>{await api("release",{id,lease:leases.get(id)});leases.delete(id);await refresh()});
  }
}
el("join").onsubmit=run(async()=>{
  token=el("token").value.trim();await refresh();el("token").value="";
  el("login").hidden=true;el("desk").hidden=false;
});
el("reload").onclick=run(refresh);
el("exit").onclick=()=>location.reload();
el("send").onreset=()=>{parentJob=null};
el("send").onsubmit=run(async()=>{
  const task=el("task").value;
  if(task.length>12000)throw new Error("12,000자 이내로 줄여주세요.");
  const job=await api("send",{task,to:el("peer").value,parent:parentJob});
  el("send").reset();current=job.id;await refresh();
});
