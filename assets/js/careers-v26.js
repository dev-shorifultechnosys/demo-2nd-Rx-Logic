/* Two independent filters for the private archive of public job references.
   No network submission; all jobs remain readable without JavaScript. */
(() => {
 const area=document.querySelector('[data-v26-jobs]');
 if(!area)return;
 const team=area.querySelector('[data-v26-team]'),location=area.querySelector('[data-v26-location]'),count=area.querySelector('.result-count'),empty=area.querySelector('.empty'),reset=area.querySelector('[data-v26-reset]');
 if(!team||!location||!count||!empty||!reset)return;
 const rows=Array.from(area.querySelectorAll('[data-v26-job]'));
 const ja=document.documentElement.lang==='ja';
 function filter(){
   let n=0;
   for(const row of rows){
     const fit=(team.value==='all'||row.dataset.team===team.value)&&(location.value==='all'||row.dataset.location.split('|').includes(location.value));
     row.hidden=!fit;if(fit)n++;
   }
   count.textContent=ja?n+' 件':n+(n===1?' reference':' references');
   empty.hidden=n>0;
 }
 team.addEventListener('change',filter);location.addEventListener('change',filter);
 reset.addEventListener('click',()=>{team.value='all';location.value='all';filter();});
 filter();
})();
