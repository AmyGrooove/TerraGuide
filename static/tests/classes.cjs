const {chromium}=require('playwright-core'),assert=require('node:assert/strict'),path=require('node:path')
const url=require('node:url').pathToFileURL(path.resolve(__dirname,'../../terraria-guide-classes.html')).href
;(async()=>{
 const b=await chromium.launch({channel:'msedge',args:['--disable-background-networking']})
 try{
 const c=await b.newContext({offline:true,viewport:{width:1366,height:900}}),p=await c.newPage(),errors=[]
 p.on('pageerror',e=>{errors.push(e.message);console.log(e.stack.slice(0,350))})
 await p.goto(url);await p.screenshot({path:__dirname+'/screenshots/screen.png'})
 const results=await p.evaluate(async()=>{
 const issues=[];let count=0
 await Promise.all(Object.entries(db.art).map(async([id,src])=>{let im=new Image();im.src=src;try{await im.decode()}catch{issues.push(id)}}))
 for(const id of keys(C)){
  changeClass(id);tab('route')
  for(const k of O){
   selected=k;render();count++
   if((options(k).slot1.length>1?document.querySelector('#pick-slot1-0')?.getAttribute('aria-pressed')!=='true':!!document.querySelector('#pick-slot1-0'))||options(k).recovery)issues.push([id,k,'default'])
   for(const g of ['weapon','armor']){
    const opts=C[id].builds[k][g]
    if(g==='weapon'?(opts.length<1||opts.length>3):(!opts.length||opts.length>2))issues.push([id,k,g])
    for(const o of opts){
     if(new Set(o.items.map(x=>x.id)).size!==o.items.length)issues.push([k,g,'duplicates'])
     for(const x of o.items)if(!I[x.id]?.url.includes('wiki.gg/')||x.prefix&&!P[x.prefix])issues.push([id,k,x.id])
    }
   }
   for(let w=0;w<C[id].builds[k].weapon.length;w++){
    state.picks[k]={weapon:w}
    const opts=options(k)
    if(opts.support?.length!==1||!opts.support[0].items.length||opts.support[0].items.some(x=>!I[x.id]?.url||x.n<1))issues.push([k,id,w,'support'])
    const slots=slotKeys.filter(g=>opts[g])
    const wingSlots=slots.filter(g=>opts[g].some(o=>{
     const key=o.items[0].id
     return / Wings$/.test(I[key].en)||['BeeEnchant','LifeForce','GelicWings','FlightMasterySoul','DimensionSoul'].includes(key)||I[key].en==='Celestial Starboard'
    }))
    if(wingSlots.length>1)issues.push([id,k,w,'wings'])
    const stage=O.indexOf(k)
    if(stage<13&&I[opts.slot1[0].items[0].id].en!=='Terraspark Boots')issues.push([id,k,w,'boots'])
    const weapon=opts.weapon[w].items
    if(I[weapon[0].id].en==='Blood Rain Bow'&&!I[weapon[1].id].en.endsWith('Arrow'))issues.push([id,k,w,'ammo'])
    const ids=slots.flatMap(g=>opts[g].map(o=>o.items[0].id))
    if(stage>=32){
     if(slots.flatMap(g=>opts[g].slice(0,1)).filter(o=>I[o.items[0].id].mod==='Returnal').length<7)issues.push([id,k,w,'Fargo'])
     if(stage<41&&ids.some(x=>['CosmoForce','UniverseCore'].includes(x)))issues.push([id,k,w,'Eridanium'])
     if(stage<42&&[...ids,...weapon.map(x=>x.id)].some(x=>['Blender','OmniscienceStaff','TheDestroyer','UmbraRegalia','GeminiGlaives','NukeFishron','DragonsDemise','Landslide','UniverseSoul','TerrariaSoul','DimensionSoul','MasochistSoul'].includes(x)))issues.push([id,k,w,'AbomEnergy'])
     const ammo={MoonBow:'Wooden Arrow',EaterLauncher:'Rocket III',TheBigSting:'Crystal Dart',NukeFishron:'Rocket III',DragonsDemise:'Gel'}[weapon[0].id]
     if(ammo&&I[weapon[1]?.id]?.en!==ammo)issues.push([id,k,w,'ammo'])
    }
    if(slots.length!==(O.indexOf(k)<14?6:O.indexOf(k)<31?7:8)||slots.some(g=>!opts[g].length||opts[g].length>3)||new Set(ids).size!==ids.length)issues.push([id,k,w,'slots'])
    for(const g of ['armor',...slots])for(const opt of opts[g])for(const x of opt.items)if(!I[x.id]?.url.includes('wiki.gg/')||!P[x.prefix])issues.push([id,k,x.id])
   }
   delete state.picks[k]
   if(document.body.scrollWidth>innerWidth||!document.querySelector('.detail .slot'))issues.push([id,k,'layout'])
  }
 }
 return [count,issues.length,issues.slice(0,8)]
 })
 console.log(results);assert.deepEqual(results,[215,0,[]])
 await p.locator('[data-tab=classes]').click();await p.locator('[data-class=ranger]').click()
 await p.click('[data-tab=route]');await p.click('[data-boss=golem]')
 const current=()=>p.evaluate(()=>[options(selected).armor[0].label,slotKeys.filter(g=>options(selected)[g]).map(g=>I[options(selected)[g][0].items[0].id].en)])
 assert((await current())[0].includes('пули'))
 await p.click('#pick-weapon-1');const [helm,items]=await current()
 assert(helm.includes('стрелы')&&items.includes('Molten Quiver'))
 await p.click('#pick-armor-1');assert.equal(await p.getAttribute('#pick-armor-1','aria-pressed'),'true')
 await p.locator('[data-tab=classes]').click();await p.locator('[data-class=yoyo]').click()
 await p.locator('[data-tab=route]').click()
 const boss=()=>p.locator('.hero').getAttribute('data-boss')
 for(const k of ['trojan','king','bee'])await p.check('#kill-'+k)
 assert.equal(await p.locator('.step input:checked').count(),3)
 await p.click('[data-tab=home]');assert.equal(await boss(),'menace')
 await p.click('#pick-slot1-1');await p.locator('.slot input').first().check()
 await p.reload();assert.equal(await boss(),'menace')
 assert.equal(await p.getAttribute('#pick-slot1-1','aria-pressed'),'true');assert(await p.locator('.slot input').first().isChecked())
 await p.click('[data-tab=route]');await p.uncheck('#kill-bee');await p.click('[data-tab=home]');assert.equal(await boss(),'eye')
 await p.click('[data-tab=collection]');await p.click('[data-tab=boost]');await p.fill('#amount-Life_Crystal','8');await p.check('#check-Demon_Heart')
 await p.click('[data-tab=book]');await p.click('summary');assert.equal(await p.locator('details.reference').count(),4);assert.deepEqual(await p.locator('details.reference summary small').allTextContents(),['22','65','19','17'])
 await p.click('[data-tab=classes]');await p.click('[data-class=warrior]');await p.click('[data-tab=home]');assert.equal(await boss(),'trojan')
 await p.setViewportSize({width:375,height:812})
 const issues=await p.evaluate(()=>{let a=[];for(const id of keys(C)){changeClass(id);for(const pg of ['home','route','boost','book','classes']){tab(pg);if(pg==='book')document.querySelector('details').open=true;if(document.body.scrollWidth>innerWidth)a.push([id,pg])}}tab('home');return a})
 await p.screenshot({path:__dirname+'/screenshots/narrow.png'});assert.deepEqual(issues,[]);assert.deepEqual(errors,[])
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})

