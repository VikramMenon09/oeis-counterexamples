// conjecture text is plain text with $...$ math
document.querySelectorAll('.tex').forEach(el=>{
  const parts=el.textContent.split(/\$([^$]+)\$/); el.textContent='';
  parts.forEach((p,i)=>{
    if(i%2){ // keep the punctuation after a formula on its line
      const w=document.createElement('span'),s=document.createElement('span'),tail=(parts[i+1].match(/^[^\s]{1,3}(?=\s|$)/)||[''])[0];
      katex.render(p,s,{throwOnError:false}); w.append(s);
      if(tail){w.style.whiteSpace='nowrap'; w.append(tail); parts[i+1]=parts[i+1].slice(tail.length)}
      el.append(w);
    } else el.append(p);
  });
});
const list=document.getElementById('list');
if(list){
  const $=id=>document.getElementById(id), items=[...list.children];
  const run=()=>{
    const q=$('q').value.trim().toLowerCase(),a=$('area').value,s=$('sort').value; let n=0;
    items.forEach(li=>{li.hidden=!(li.dataset.q.includes(q)&&(!a||li.dataset.area===a)); n+=!li.hidden});
    items.sort((x,y)=>s==='id'?x.dataset.id.localeCompare(y.dataset.id):x.dataset.none-y.dataset.none||(x.dataset.n-y.dataset.n)*(s==='n'?1:-1)).forEach(li=>list.append(li));
    $('count').textContent=n+' shown'; $('none').hidden=n>0;
  };
  ['q','area','sort'].forEach(i=>$(i).addEventListener('input',run));
  $('clear').onclick=()=>{$('q').value='';$('area').value='';run()};
}
