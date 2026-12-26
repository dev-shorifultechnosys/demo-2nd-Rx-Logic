/* Deterministic DOM fixture, exercises the actual script without a browser.
   CSS rendering must still be tested in a real browser. */
import fs from 'node:fs';
import vm from 'node:vm';
import assert from 'node:assert/strict';
const script=fs.readFileSync(new URL('../assets/js/hero-v29.js',import.meta.url),'utf8');
let checks=0;
const eq=(a,b)=>{assert.equal(a,b);checks++};
for(const locale of ['en','ja']){
 const txt=locale==='ja'?['一時停止','再開','構成のアニメーションを一時停止','構成のアニメーションを再開']:['Pause animation','Resume animation','Pause architecture animation','Resume architecture animation'];
 for(const reducedInitially of [false,true]){
  let change,visibility,intersection,click;
  const pause={hidden:false},play={hidden:true},label={textContent:''}, attrs={};
  const button={hidden:true,dataset:{pauseLabel:txt[0],resumeLabel:txt[1],pauseName:txt[2],resumeName:txt[3]},querySelector:q=>({'[data-v29-pause]':pause,'[data-v29-play]':play,'[data-v29-motion-label]':label}[q]),addEventListener:(n,f)=>{if(n==='click')click=f},setAttribute:(n,v)=>attrs[n]=v};
  const flow={dataset:{flowMotion:'static'},querySelector:q=>q==='[data-v29-toggle]'?button:null};
  const mq={matches:reducedInitially,addEventListener:(n,f)=>{eq(n,'change');change=f}};
  const doc={hidden:false,querySelector:q=>q==='[data-v29-flow]'?flow:null,addEventListener:(n,f)=>{eq(n,'visibilitychange');visibility=f}};
  class Observer{constructor(fn){intersection=fn}observe(e){eq(e,flow)}}
  vm.runInNewContext(script,{window:{matchMedia:q=>{eq(q,'(prefers-reduced-motion: reduce)');return mq},IntersectionObserver:Observer},document:doc});
  eq(flow.dataset.flowMotion,reducedInitially?'static':'running');eq(button.hidden,reducedInitially);
  mq.matches=false;change();eq(flow.dataset.flowMotion,'running');eq(button.hidden,false);eq(label.textContent,txt[0]);eq(attrs['aria-label'],txt[2]);
  click();eq(flow.dataset.flowMotion,'paused');eq(pause.hidden,true);eq(play.hidden,false);eq(label.textContent,txt[1]);eq(attrs['aria-label'],txt[3]);
  intersection([{target:flow,isIntersecting:false}]);eq(flow.dataset.flowMotion,'paused');
  intersection([{target:flow,isIntersecting:true}]);eq(flow.dataset.flowMotion,'paused');eq(label.textContent,txt[1]);
  click();eq(flow.dataset.flowMotion,'running');eq(pause.hidden,false);eq(play.hidden,true);eq(attrs['aria-label'],txt[2]);
  intersection([{target:flow,isIntersecting:false}]);eq(flow.dataset.flowMotion,'paused');eq(label.textContent,txt[0]);
  intersection([{target:flow,isIntersecting:true}]);eq(flow.dataset.flowMotion,'running');
  doc.hidden=true;visibility();eq(flow.dataset.flowMotion,'paused');
  doc.hidden=false;visibility();eq(flow.dataset.flowMotion,'running');
  click();eq(flow.dataset.flowMotion,'paused');mq.matches=true;change();eq(flow.dataset.flowMotion,'static');eq(button.hidden,true);
  mq.matches=false;change();eq(flow.dataset.flowMotion,'paused');eq(button.hidden,false);eq(label.textContent,txt[1]);
  click();eq(flow.dataset.flowMotion,'running');
 }
}
// Without a diagram, or a media-query API, the controller should do nothing.
vm.runInNewContext(script,{window:{},document:{querySelector:()=>null}});checks++;
const fallback={dataset:{flowMotion:'static'}};
vm.runInNewContext(script,{window:{},document:{querySelector:()=>fallback}});eq(fallback.dataset.flowMotion,'static');
const result={status:'PASS',assertions:checks,scope:'Actual controller in EN/JA DOM fixtures: pause/resume, visibility, offscreen pause, reduced-motion, missing API fallback. Not a rendered animation test.'};
fs.writeFileSync(new URL('../docs/v29-motion-controller.json',import.meta.url),JSON.stringify(result,null,2)+'\n');
console.log(JSON.stringify(result,null,2));
