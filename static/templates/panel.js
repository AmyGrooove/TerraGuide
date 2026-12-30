'use strict';
const {items:I,bosses:B,perks:U,prefixes:P,order:O,classes:C}=db
const $=id=>document.getElementById(id),keys=Object.keys,entries=Object.entries,has=(o,k)=>Object.hasOwn(o,k),map=(a,fn)=>a.map(fn).join('')
const esc=x=>String(x??'').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;').replaceAll("'","&#39;")
function art(id,cl=''){
 const src=db.art[id]
 if(!src)return ''
 return `<img alt="" class="${cl}" src="${esc(src)}">`
}
const icon=n=>`<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${paths[n]}"/></svg>`
const external=(href,t,body)=>`<a href="${esc(href)}" title="Вики · ${esc(t)}" aria-label="Вики · ${esc(t)}" target="_blank" rel="noopener noreferrer"${body?'':' class="wiki"'}>${body||''} ${icon('external')}</a>`
const wiki=x=>external(x.url,x.ru)
const prefix='terraguide:'+db.pack+':',roleKey=prefix+'activeClass',memory=new Map()
const tabs={home:['Дашборд','home'],route:['Маршрут','map'],book:['Справочник','book']}
tabs.boost=['Усиления','spark']
const groups={support:['Вспомогательные предметы','box'],weapon:['Оружие','sword'],armor:['Броня','shield'],accessories:['Аксессуары','gem'],summon:['Призыв','spark']}
const slotKeys=Array.from({length:8},(_,i)=>'slot'+(i+1))
let role=keys(C)[0],page='home',lastPage='home',selected='',query='',state
try{const saved=localStorage.getItem(roleKey);if(saved&&has(C,saved))role=saved}catch{}
const fresh=()=>({version:2,revision:3,pack:db.pack,profile:role,kills:[],checked:{},used:{},picks:{},amounts:{},recipes:{}})
const valid=(v,n)=>Number.isInteger(v)&&v>=0&&v<=n
function parse(raw){
 const s=JSON.parse(raw),out=fresh()
 const fail=()=>{throw Error('Проверьте файл и выбранный класс. Прогресс не изменён.')}
 if(!s||![1,2].includes(s.version)||s.profile!==role||s.pack!==db.pack||!Array.isArray(s.kills)||s.kills.some(k=>!O.includes(k)))fail()
 out.kills=[...new Set(s.kills)]
 for(const [id,n] of entries(s.used||{})){
  if(!has(U,id)||!valid(n,U[id].cap))fail()
  out.used[id]=n
 }
 if(s.version===1){
  for(const [id,n] of entries(s.stock||{}))if(has(I,id)&&n>0)out.checked[id]=true
 }else{
  for(const [id,v] of entries(s.checked||{})){
   if(typeof v!=='boolean')fail();if(!has(I,id))continue
   if(v)out.checked[id]=true
  }
  for(const [k,obj] of entries(s.picks||{})){
   if(!has(C[role].builds,k))fail()
   out.picks[k]={}
   for(const [g,j] of entries(obj)){
    if(g==='accessories'||g==='recovery')continue
    const opts=db.linked[role]?.[k]?.[obj.weapon||0]?.[g]??C[role].builds[k][g]
    if((!has(groups,g)&&!slotKeys.includes(g))||!opts||!valid(j,2))fail();if(j>=opts.length)continue
    out.picks[k][g]=j
   }
  }
 }
 for(const [id,n] of entries(s.amounts||{})){
  if(!valid(n,99999))fail()
  if(!has(I,id))continue
  if(out.checked[id]&&n)out.amounts[id]=n
 }
 for(const [id,n] of entries(s.recipes||{})){
  if(!has(db.tracker.recipes||{},id)||!valid(n,db.tracker.recipes[id].length-1))fail()
  out.recipes[id]=n
 }
 return out
}
function warn(msg){$('warning').textContent=msg}
function load(){
 warn('')
 if(memory.has(role))return memory.get(role)
 try{
  const raw=localStorage.getItem(prefix+'v2:'+role)||localStorage.getItem(prefix+role)
  if(raw)return parse(raw)
 }catch{warn('Не удалось прочитать сохранение. Можно импортировать JSON через значок дискеты.')}
 return fresh()
}
function save(){
 memory.set(role,state)
 try{localStorage.setItem(prefix+'v2:'+role,JSON.stringify(state));if(!db.template)localStorage.setItem(roleKey,role)}
 catch{warn('Браузер блокирует сохранение. Перед выходом экспортируйте JSON.')}
}
function openSave(){
 $('summary').textContent=C[role].name+' · Победы '+state.kills.length+' / '+O.length+'. Прогресс хранится отдельно для каждого класса.'
 $('savebox').showModal()
}
function download(){
 const a=document.createElement('a')
 a.href=URL.createObjectURL(new Blob([JSON.stringify(state,null,2)],{type:'application/json'}))
 a.download='terraguide-'+role+'.json';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),2000)
}
async function upload(el){
 const f=el.files[0];el.value='';if(!f)return
 try{
  const next=parse(await f.text())
  if(!confirm('Заменить прогресс этого класса данными из файла?'))return
  state=next;save();$('savebox').close();selected=routeTarget();query='';render(true)
 }catch(e){alert(e.message)}
}
function resetProgress(){
 if(!confirm('Сбросить отметки и выбор комплектов для класса «'+C[role].name+'»?'))return
 state=fresh();save();$('savebox').close();selected=now();tab('home')
}
const killed=k=>state.kills.includes(k)
const lastVictory=()=>O.reduce((m,k,i)=>killed(k)?i:m,-1)
function now(){return O[lastVictory()+1]}
function routeTarget(){return now()||(db.template?O.at(-1):'final')}
function tab(p){
 if(p==='classes'){if(page==='classes')p=lastPage;else lastPage=page}
 if(p==='route'&&page!=='route'&&page!=='classes'){selected=routeTarget();query=''}
 page=p;render(true)
}
function changeClass(id){
 if(!has(C,id))return
 const target=page==='classes'?lastPage:page
 memory.set(role,state);role=id;state=load();save()
 if(target!=='route')selected=routeTarget()
 page=target;render(true)
}
function mark(k,on){
 state.kills=O.filter(id=>id===k?on:killed(id))
 save()
 const finished=on&&!db.template&&state.kills.length===O.length
 if(page==='home'||finished)selected=routeTarget()
 if(finished)query=''
 render(page==='home'||finished)
}
function checkItem(id,on){
 if(on)state.checked[id]=true;else {delete state.checked[id];delete state.amounts[id]}
 save();render()
}
function use(id,n){
 const value=Math.max(0,Math.min(U[id].cap,Math.trunc(Number(n))||0))
 state.used[id]=value;save()
 const check=$('check-'+id),input=$('amount-'+id)
 check.checked=value===U[id].cap;check.indeterminate=value>0&&!check.checked
 check.closest('.slot').classList.toggle('checked',check.checked)
 if(input)input.value=value
 $('boostcount').textContent=boostCount()
}
function pick(k,g,j){
 const picks=state.picks[k]??={}
 picks[g]=Number(j)
 if(g==='weapon'){
  const kit=options(k)
  for(const name of ['armor',...slotKeys])if(picks[name]>=kit[name]?.length)delete picks[name]
 }
 save();render()
}
function options(k){
 const b=C[role].builds[k],j=state.picks[k]?.weapon||0
 return {...b,...db.linked[role]?.[k]?.[j]}
}
function tiles(k,g,opts,j){
 if(opts.length<2)return ''
 return `<div class="tiles ${g}" role="group" aria-label="${groups[g][0]}" style="--count:${opts.length}">${map(opts,(v,i)=>{
 const items=v.items.map(x=>I[x.id])
 const label=esc(v.label)
 return `<button id="pick-${g}-${i}" class="variant" title="${esc(items.map(x=>x.ru).join(' · '))}" aria-pressed="${j===i}" onclick="pick('${k}','${g}',${i})">
 <b class="rank">${i+1}</b><span class="preview">${map(items,a=>art(a.icon))}</span><span class="vlabel">${label}</span>${i===j?icon('check'):''}</button>`
 })}</div>`
}
function header(){
 return `<div class="brand">${art(db.logo)}<span>Terra<em>Guide</em></span></div>
 <nav aria-label="Разделы">${map(entries(tabs),([id,[name,ic]])=>`<button data-tab="${id}" class="${page===id?'on':''}" onclick="tab('${id}')">${icon(ic)}${name}</button>`)}</nav>
 <div class="tools">${db.template?'':`<button data-tab="classes" class="classbtn ${page==='classes'?'on':''}" title="Выбор класса" aria-label="Класс · ${C[role].name}" onclick="tab('classes')">${art(C[role].icon)}${C[role].name}${icon('chevron')}</button>`}
 <button title="Сохранение" aria-label="Сохранение" class="bare" onclick="openSave()">${icon('save')}</button></div>`
}
function classes(){
 return `<div class="section-head"><h1>Выбор класса</h1></div><div class="roles">${map(entries(C),([id,c])=>`<button class="role role-${id} ${role===id?'on':''}" aria-pressed="${role===id}" data-class="${id}" onclick="changeClass('${id}')"><span class="portrait">${art(c.icon)}</span>${c.name}<small>${role===id?'✓ Выбран':'Выбрать'}</small></button>`)}</div>`
}
function item(k,g,x){
 const id=x.id,a=I[id],ok=owned(id)>=x.n,roll=P[x.prefix],cid='item-'+g+'-'+id
 return `<div class="slot ${ok?'checked':''}"><input type="checkbox" id="${cid}" ${ok?'checked':''} onchange="stock('${id}',this.checked?${x.n}:0)">
 <label for="${cid}" title="${esc(a.en)} · ${esc(a.mod)}">${art(a.icon)}<span>${esc(a.ru)}${g==='accessories'&&a.mod==='Returnal'?'<i class="fmark" title="Fargo’s Souls">F</i>':''}${x.n>1?' × '+x.n:''}</span></label>
 ${roll?`<span class="roll" title="${esc(roll[1]+' · '+roll[3])}">${esc(roll[0])}</span>`:''}${wiki(a)}</div>`
}
function kit(k){
 const b=options(k)
 let total=0,have=0
 function panel(g){
  const opts=b[g];if(!opts?.length)return ''
  const [name,ic]=groups[g],j=opts[state.picks[k]?.[g]]?state.picks[k][g]:0,items=opts[j].items
  total+=items.length;have+=items.filter(x=>owned(x.id)>=x.n).length
  return `<section class="panel"><div class="panelhead split"><div class="line">${icon(ic)}<h2>${name}</h2></div>
  <small>${items.filter(x=>owned(x.id)>=x.n).length} / ${items.length}</small></div>
  ${opts.length>1?'<div class="priority">По приоритету · № 1 — основной выбор</div>':''}
  ${tiles(k,g,opts,j)}
  ${map(items,x=>item(k,g,x))}</section>`
 }
 function accessories(){
  const slots=slotKeys.filter(g=>b[g])
  if(!slots.length)return ''
  const selected=slots.map(g=>(b[g][state.picks[k]?.[g]]||b[g][0]).items[0])
  const ready=selected.filter(x=>owned(x.id)>=x.n).length
  total+=slots.length;have+=ready
  return `<section class="panel"><div class="panelhead split"><div class="line">${icon('gem')}<h2>Аксессуары</h2></div><small>${ready} / ${slots.length}</small></div>
  ${slots.some(g=>b[g].length>1)?'<div class="priority">Слева — основной вариант</div>':''}
  ${map(slots,(g,i)=>`<div class="gear-choice"><div class="gear-options" role="group" aria-label="Слот ${g.slice(4)}">
  <small>Слот ${g.slice(4)}${g==='slot8'?' · Пакт':''}</small>
  ${map(b[g].length>1?b[g]:[],(o,j)=>{
   const x=o.items[0],a=I[x.id]
   return `<button id="pick-${g}-${j}" title="${esc(a.ru)}" aria-label="${esc(a.ru)}" aria-pressed="${x===selected[i]}" onclick="pick('${k}','${g}',${j})">${art(a.icon)}</button>`
  })}</div>
  ${item(k,'accessories',selected[i])}</div>`)}</section>`
 }
 const left=panel('weapon')+panel('armor')+panel('summon'),right=accessories()+panel('support')
 if(!total)return '<div class="empty muted">Для этого боя предметы не указаны.</div>'
 return `<div class="kithead split"><h2>Что собрать</h2><div class="line"><small id="collected">Собрано ${have} из ${total}</small><div class="meter"><i style="width:${100*have/total}%"></i></div></div></div>
 <div class="kit ${right?'':'single'}"><div class="left">${left}</div>${right?`<div class="left">${right}</div>`:''}</div>`
}

function home(){
 const k=now()
 if(!k)return `<section class="panel empty"><h1>Финальный босс побеждён</h1><p class="muted">Отмечено побед · ${state.kills.length} из ${O.length}</p><button onclick="tab('route')">Открыть маршрут</button></section>`
 const b=B[k]
 return `<section class="hero" data-boss="${k}"><canvas id="sky"></canvas>${art(b.hero,'boss'+(b.icon===b.hero?' small':''))}
 <div class="copy"><div class="eyebrow"><span class="mode">Masochist</span>Следующий босс · ${String(O.indexOf(k)+1).padStart(2,'0')} / ${O.length}</div>
 <h1>${external(b.url,b.ru,esc(b.ru))}</h1>
 <div class="hero-meta">${esc(db.stages[b.stage].name)} <span>·</span> ${state.kills.length} из ${O.length} побеждено</div>
 <div class="actions"><button class="primary"  onclick="mark('${k}',true)">${icon('check')}Отметить победу</button><button onclick="tab('route')">Маршрут ${icon('right')}</button></div></div></section>${kit(k)}`
}
function bossList(){
 const skipped=new Set(O.slice(0,Math.max(0,lastVictory())).filter(k=>!killed(k)))
 let stage='',q=query.toLowerCase().trim()
 const bosses=map(O.filter(k=>(B[k].ru+' '+B[k].en).toLowerCase().includes(q)),k=>{
  const b=B[k],newStage=stage!==b.stage;stage=b.stage
  return `${newStage?'<div class="stage">'+esc(db.stages[stage].name)+'</div>':''}<div class="step ${selected===k?'active':''}"><input type="checkbox" id="kill-${k}" title="Победа · ${esc(b.ru)}" aria-label="Победа · ${esc(b.ru)}" ${killed(k)?'checked':''} onchange="mark('${k}',this.checked)"><button data-boss="${k}" onclick="selected='${k}';render();document.querySelector('.detail').scrollTop=0">${art(b.icon)}${esc(b.ru)}${skipped.has(k)?'<span class="skipped" role="img" aria-label="Пропущен" title="Пропущен">!</span>':''}</button></div>`
 })
 const final=!db.template&&'финал final'.includes(q)?`<div class="stage">После всех боссов</div>
 <div class="step ${selected==='final'?'active':''}"><button data-final onclick="selected='final';render();document.querySelector('.detail').scrollTop=0">${art(I.EternitySoul.icon)}Финал</button></div>`:''
 return bosses+final||'<p class="empty muted">Ничего не найдено</p>'
}
function route(){
 const b=B[selected]
 return `<div class="section-head"><h1>Маршрут</h1><small>Победы · ${state.kills.length} / ${O.length}</small></div>
 <div class="route"><section class="panel rail" id="rail"><input type="search" placeholder="Поиск по маршруту" aria-label="Поиск по маршруту" value="${esc(query)}" oninput="query=this.value;$('steps').innerHTML=bossList()"><div id="steps">${bossList()}</div></section>
 <div class="detail"><div class="bosshead line">${selected==='final'?`${art(I.EternitySoul.icon)}<h2>Финал · ${esc(C[role].name)}</h2>`:`${art(b.icon)}<h2>${external(b.url,b.ru,esc(b.ru))}</h2>`}</div>${kit(selected)}</div></div>`
}
const boostCount=()=>keys(U).filter(k=>state.used[k]===U[k].cap).length+' / '+keys(U).length
function boost(){
 return `<div class="section-head"><h1>Усиления</h1><small id="boostcount">${boostCount()}</small></div>
 <div class="boostgrid">${map([['Накопительные',keys(U).filter(k=>U[k].cap>1)],['Fargo’s и Split',keys(U).filter(k=>U[k].cap===1&&I[k].mod!=='Terraria')],['Terraria',keys(U).filter(k=>U[k].cap===1&&I[k].mod==='Terraria')]],([name,ids])=>`<section class="panel boosts"><div class="panelhead split"><h2>${name}</h2><small>${ids.length}</small></div>${map(ids,id=>{
 const {cap}=U[id]
 const a=I[id],n=state.used[id]||0
 return `<div class="slot ${n===cap?'checked':''}"><input id="check-${id}" type="checkbox" ${n===cap?'checked':''} onchange="use('${id}',this.checked?${cap}:0)">
 <label for="check-${id}" title="${esc(a.en)} · ${esc(a.mod)}">${art(a.icon)}<span>${esc(a.ru)}</span></label>
 ${cap>1?`<input type="number" id="amount-${id}" aria-label="${esc(a.ru)} · количество" value="${n}" min="0" max="${cap}" oninput="if(this.value!=='')use('${id}',this.value)" onchange="use('${id}',this.value)"><small>/ ${cap}</small>`:''}${wiki(a)}</div>`
 })}</section>`)}</div>`
}
function book(){
 function modifiers(title,ic,filter){
  const mods=entries(P).filter(([id,p])=>filter(id,p))
  const url=ic==='shield'?'https://splitmod.wiki.gg/wiki/Armor_modifiers':'https://terraria.wiki.gg/wiki/Modifiers'
  return block(title,ic,mods.length,`<div class="ref">${external(url,title,'Wiki')}</div>
  ${map(mods,([id,[ru,en,part,effect]])=>`<div class="mod"><b>${esc(ru)}<small>${esc(en)}</small></b><small>${esc(part)}</small><span>${esc(effect)}</span></div>`)}`)
 }
 function block(name,ic,n,html){
  return `<details class="panel reference"><summary>${icon(ic)}<b>${name}</b><small>${n}</small>${icon('chevron')}</summary>${html}</details>`
 }
 return `<div class="section-head"><h1>Справочник</h1></div><div class="references"><input type="search" placeholder="Поиск по названию или эффекту" aria-label="Поиск в справочнике" oninput="filterBook(this.value)">
 ${modifiers('Зачарования брони · Split','shield',(_,p)=>p[4]==='Split')}
 ${modifiers('Зачарования оружия','sword',id=>/^[1-5]-/.test(id))}
 ${modifiers('Зачарования аксессуаров','gem',id=>id.startsWith('0-'))}
 ${map(db.guide,g=>block(g.title,g.icon,g.entries.length,map(g.entries,x=>{
 const a=I[x.id]
 return `<div class="tip" data-en="${esc(a.en)}">${art(a.icon)}<div><b>${esc(a.ru)}</b><p>${esc(x.text)}</p></div>${wiki(a)}</div>`
 })))}
<p hidden id="noTips">Ничего не найдено</p></div>`
}
function render(top=false){
 const pos=$('rail')?.scrollTop||0,y=$('view').scrollTop,d=document.querySelector('.detail')?.scrollTop||0,focus=document.activeElement?.id
 $('bar').innerHTML=header()
 $('view').innerHTML=({home,route,classes,book,boost})[page]()
 if(document.querySelector('.boostgrid'))for(const [id,u] of entries(U))$('check-'+id).indeterminate=state.used[id]>0&&state.used[id]<u.cap
 if(page==='route'){
  const r=$('rail'),active=r.querySelector('.active')
  document.querySelector('.detail').scrollTop=top?0:d
  r.scrollTop=top&&active?active.offsetTop-r.clientHeight/2:pos
 }
 if(!top&&focus)$(focus)?.focus({preventScroll:true})
 landscape();$('view').scrollTop=top?0:y
}
state=load();selected=routeTarget()
window.addEventListener('resize',landscape)
render(true)

