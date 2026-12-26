import fs from 'node:fs';
import vm from 'node:vm';
import assert from 'node:assert/strict';
const code=fs.readFileSync(new URL('../assets/js/careers-v26.js',import.meta.url),'utf8');
let assertions=0;
for(const lang of ['en','ja']){
 const event=()=>({value:'all',addEventListener(n,f){this[n]=f}});
 const team=event(),location=event(),reset=event(),count={},empty={};
 const rows=[{dataset:{team:'Engineering',location:'India'}},{dataset:{team:'Engineering',location:'India'}},{dataset:{team:'Sales & Marketing',location:'United States|Japan|Europe'}}];
 const area={querySelector:s=>({'[data-v26-team]':team,'[data-v26-location]':location,'[data-v26-reset]':reset,'.result-count':count,'.empty':empty}[s]),querySelectorAll:()=>rows};
 vm.runInNewContext(code,{document:{querySelector:()=>area,documentElement:{lang}}});
 const eq=(a,b)=>{assert.deepEqual(a,b);assertions++};
 const visible=()=>rows.map(r=>!r.hidden);
 eq(visible(),[true,true,true]);eq(empty.hidden,true);
 team.value='Engineering';team.change();eq(visible(),[true,true,false]);
 location.value='Japan';location.change();eq(visible(),[false,false,false]);eq(empty.hidden,false);
 team.value='Sales & Marketing';team.change();eq(visible(),[false,false,true]);eq(empty.hidden,true);
 eq(count.textContent,lang==='ja'?'1 件':'1 reference');
 location.value='Europe';location.change();eq(visible(),[false,false,true]);
 reset.click();eq(visible(),[true,true,true]);eq(team.value,'all');eq(location.value,'all');
}
console.log(JSON.stringify({status:'PASS',assertions,scope:'EN/JA two-filter DOM fixture: intersection, no matches, multi-location and reset'}));
