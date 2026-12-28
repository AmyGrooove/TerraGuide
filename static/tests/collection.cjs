const {chromium}=require('playwright-core'),assert=require('node:assert/strict'),path=require('node:path')
;(async()=>{
 const b=await chromium.launch({channel:'msedge',args:['--disable-background-networking']})
 try{
 const p=await b.newPage({offline:true,viewport:{width:1280,height:800}}),errors=[]
 p.on('pageerror',e=>errors.push(e.message))
 await p.goto(require('node:url').pathToFileURL(path.resolve(__dirname,'../../terraria-guide-classes.html')).href)
 const shot=name=>p.screenshot({path:__dirname+'/screenshots/'+name+'.png'})
 await p.locator('[id^=item-support-]').first().check()
 await p.click('[data-tab=collection]')
 await p.click('[data-item=UniverseSoul] + .branchbar button:first-child')
 assert(await p.locator('.branches .branches').count())
 await p.click('[data-item=UniverseSoul] + .branchbar button:first-child')
 await p.fill('.part input[type=number]','17');await p.keyboard.press('Tab')
 assert(await p.locator('[data-item=UniverseSoul] input').isDisabled())
 await shot('tree')
 assert.equal(await p.locator('.craftgraph .drill').count(),0)
 await p.click('[data-item=TerrariaSoul] + .branchbar button')
 await p.click('[data-item=TerraForce] + .branchbar button')
 await p.click('[data-item=CopperEnchant] + .branchbar button')
 await p.locator('[data-item=CopperEnchant]').locator('xpath=../..').locator('.branches input[type=checkbox]:enabled').first().check()
 assert.equal(await p.locator('select,input[type=search],#contents').count(),0)
 await p.click('[data-tab=boost]')
 await p.click('.collecttabs button:first-child')
 assert(await p.locator('.craftgraph').count())
 await p.reload();await p.click('[data-tab=collection]')
 assert(!await p.locator('[data-item=UniverseSoul] input').isChecked())
 assert.equal(await p.inputValue('[data-item=EternalEnergy] input[type=number]'),'17')
 await p.evaluate(()=>{
  const saved=state
  state=fresh()
  state.checked.UniverseSoul=true
  state.checked.EternitySoul=true
  if(collected('EternitySoul',1)||collected('UniverseSoul',1))throw Error('Manual parent')
  const fill=(id,n)=>{
   if(db.tracker.recipes[id])return ingredients(id).forEach(x=>fill(x.ids[0],x.n*n))
   state.checked[id]=true;state.amounts[id]=Math.max(n,owned(id))
  }
  fill('Bounshroom',1)
  if(collected('Bounshroom',25))throw Error('Missing multiplier')
  fill('EternitySoul',1)
  render(true)
  const checked=id=>document.querySelector('[data-item="'+id+'"] input').checked
  if(!checked('UniverseSoul')||!checked('EternitySoul'))throw Error('Missing recursive check')
  state.amounts.EternalEnergy=29;render()
  if(checked('EternitySoul'))throw Error('Insufficient quantity')
  state=saved;render(true)
 })

 await p.click('[data-tab=book]');await p.fill('input[type=search]','campfire')
 assert.equal(await p.locator('.tip:visible').count(),1)
 await p.fill('input[type=search]','');await p.locator('summary').first().click();await shot('book')
 for(const width of [1280,920,768,560,375,320]){
  await p.setViewportSize({width,height:720})
  const issues=await p.evaluate(()=>{
   let issues=[]
   function check(name){
    for(const el of [document.documentElement,document.body,$('view'),...document.querySelectorAll('.detail,.rail,.panel,.bar')]){
     if(el.scrollWidth>el.clientWidth+1)issues.push([name,el.className||el.id,el.scrollWidth,el.clientWidth])
    }
    if(document.documentElement.scrollHeight>innerHeight||document.body.scrollHeight>innerHeight)issues.push([name,'outer'])
   }
   for(const pg of ['home','route','book','boost','classes','collection']){
    tab(pg);check(pg)
    if(pg==='route'&&innerWidth>700){
     const d=document.querySelector('.detail');d.scrollTop=100;$('rail').scrollTop=150
     if(d.scrollTop!==100||$('rail').scrollTop!==150||scrollY)issues.push(['scroll'])
    }
    if(pg==='book'){for(const el of document.querySelectorAll('details'))el.open=true;check('tips')}
   }
   if(innerWidth===320||innerWidth===1280)for(const [id,opts] of entries(db.tracker.recipes)){
    for(let i=0;i<opts.length;i++){
     state.recipes[id]=i;$('view').innerHTML=recipe(id);check(id)
     if(!document.querySelector('.part')||!db.tracker.stations[id])issues.push(id)
    }
   }
   render(true)
   return issues.slice(0,6)
  })
  console.log(width,issues);assert.deepEqual(issues,[])
  if(width===375)await shot('compact')
 }
 assert.deepEqual(errors,[])
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
