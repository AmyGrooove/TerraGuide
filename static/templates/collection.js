'use strict'
function filterBook(value){
 const q=value.trim().toLowerCase()
 let total=0
 for(const el of document.querySelectorAll('.reference')){
  let count=0
  for(const row of el.querySelectorAll('.tip,.mod')){
   row.hidden=!(el.querySelector('summary b').textContent+' '+row.textContent+' '+(row.dataset.en||'')).toLowerCase().includes(q)
   if(!row.hidden)count++
  }
  el.hidden=!count;el.open=!!q&&!!count;el.querySelector('summary small').textContent=count;total+=count
 }
 $('noTips').hidden=!!total
}
const owned=id=>state.checked[id]?state.amounts[id]||1:0
function stock(id,n){
 n=Math.min(99999,Math.max(0,Math.floor(+n)||0))
 if(n>1)state.amounts[id]=n;else delete state.amounts[id];checkItem(id,n>0)
}
function ingredients(id){return db.tracker.recipes[id][state.recipes[id]||0]}
function collected(id,n,level){
 const opts=db.tracker.recipes[id]
 if(!opts)return owned(id)>=n
 if(level>=3&&owned(id)>=n)return true
 const list=ingredients(id)
 return !!list.length && list.every(x=>fulfilled(x,n,level))
}
function fulfilled(x,n,level){
 return x.ids.some(k=>collected(k,x.n*n,level+1))
}
function ready(id,n,level,covered=false){
 const list=ingredients(id)
 return (covered?list.length:list.filter(x=>fulfilled(x,n,level)).length)+' / '+list.length
}
function part(id,n,level,inherited){
 const parent=has(db.tracker.recipes,id)
 const a=I[id],ok=inherited||collected(id,n,level)
 const control=inherited?'disabled title="Отмечено вместе с родителем"':parent&&(level<3||ok&&owned(id)<n)?'disabled title="По собранным компонентам"':`onchange="stock('${id}',this.checked?${n}:0)"`
 return `<div class="slot part ${ok?'checked':''}" data-item="${esc(id)}"><label title="${esc(a.en)}"><input type="checkbox" ${control} ${ok?'checked':''}>${art(a.icon)}<span>${esc(a.ru)}</span></label>
 ${parent||inherited?(n>1?'<small>× '+n+'</small>':''):n>1||owned(id)>1?`<input type="number" min="0" max="99999" aria-label="Количество · ${esc(a.ru)}" value="${owned(id)}" onchange="stock('${id}',this.value)">${n>1?`<small>/ ${n}</small>`:''}`:''}
 ${wiki(a)}</div>`
}
const expanded=new Set()
function toggleBranch(key){
 if(expanded.has(key))expanded.delete(key)
 else expanded.add(key)
 render()
}
function recipe(id='EternitySoul'){
 function node(id,n,path,inherited=false){
  const root=path.length===1,covered=inherited||path.length>=3&&owned(id)>=n
  const key=path.join('/'),opts=db.tracker.recipes[id],open=root||expanded.has(key)
  const branch=opts&&open
  return `<div class="node"><section class="panel">
  ${part(id,n,path.length,inherited)}
  ${opts?`<div class="branchbar">
   ${root?`<small>Компоненты · ${ready(id,n,path.length,covered)}</small>`:`<button aria-expanded="${open}" onclick="toggleBranch('${key}')">${open?'− Свернуть':'+ Состав'} · ${ready(id,n,path.length,covered)}</button>`}
   ${branch?`<small>${esc(db.tracker.stations[id])}</small>`:''}</div>`:''}
  ${branch&&opts.length>1?`<div class="switches">${map(opts,(_,j)=>`<button class="${(state.recipes[id]||0)===j?'on':''}" onclick="state.recipes['${id}']=${j};save();render()">Рецепт ${j+1}</button>`)}</div>`:''}
  </section>
  ${branch?`<div class="branches">${map(ingredients(id),x=>`<div class="branch">${x.ids.length>1?'<small>Один из вариантов</small>':''}${map(x.ids,k=>node(k,x.n*n,[...path,k],covered))}</div>`)}</div>`:''}</div>`
 }
 return `<div class="crumbs"> <button onclick="expanded.clear();render()">Свернуть все</button></div>
 <div class="craftgraph">${node(id,1,[id])}</div>
 <p class="muted">С третьего уровня можно отмечать составные предметы вместе со всеми вложенными компонентами. Если все компоненты собраны, галочка ставится автоматически. Запас общий для всех веток, материалы не списываются.</p>`
}
let boostsOpen=false
function collection(){
 const head=`<div class="section-head"><h1>Собрано</h1><small>${C[role].name}</small></div>
 <div class="switches collecttabs"><button class="${boostsOpen?'':'on'}" aria-pressed="${!boostsOpen}" onclick="boostsOpen=false;render(true)">Душа вечности</button>
 <button data-tab="boost" class="${boostsOpen?'on':''}" aria-pressed="${boostsOpen}" onclick="boostsOpen=true;render(true)">Усиления <small id="boostcount">${boostCount()}</small></button></div>`
 return head+(boostsOpen?boost():recipe())
}
