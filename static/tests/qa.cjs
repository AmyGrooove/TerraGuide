const {chromium}=require('playwright-core'),assert=require('node:assert/strict'),path=require('node:path')
;(async()=>{
 const b=await chromium.launch({channel:'msedge',args:['--disable-background-networking']})
 try{
 const p=await b.newPage({offline:true,viewport:{width:1280,height:840}}),errors=[]
 p.on('pageerror',e=>errors.push(e.message))
 await p.goto(require('node:url').pathToFileURL(path.resolve(__dirname,'../../terraria-guide-classes.html')).href)
 await p.evaluate(()=>{
 const id=C.warrior.builds.menace.weapon[0].items[0].id
 localStorage.setItem(prefix+'warrior',JSON.stringify({version:1,profile:'warrior',pack:db.pack,kills:['bee'],pos:9,used:{Life_Crystal:8},stock:{[id]:1}}))
 })
 await p.reload()
 assert.equal(await p.locator('.hero').getAttribute('data-boss'),'menace')
 assert.equal(await p.locator('.slot input:checked').count(),1)
 const migrated=await p.evaluate(()=>{
  const id=C.warrior.builds.menace.weapon[0].items[0].id
  const old={...state,checked:{[id]:true,Ironskin_Potion:true},amounts:{[id]:2,Ironskin_Potion:5}}
  const restored=parse(JSON.stringify(old))
  return [restored.kills,restored.amounts[id],Object.keys(restored.checked).length,Object.keys(restored.amounts).length]
 })
 assert.deepEqual(migrated,[['bee'],2,1,1])
 await p.click('[data-tab=collection]');await p.click('[data-tab=boost]')
 assert.equal(await p.inputValue('#amount-Life_Crystal'),'8')
 assert.equal(await p.locator('.slot .wiki').count(),24)
 await p.click('[data-tab=route]')
 await p.locator('[data-boss=moon]').click()
 assert.equal(await p.locator('.step input:checked').count(),1)
 await p.evaluate(()=>Promise.all([...document.images].map(img=>img.decode())))
 await p.screenshot({path:__dirname+'/screenshots/route.png'})
 await p.click('[aria-label=Сохранение]')
 const dl=p.waitForEvent('download')
 await p.getByText('Экспорт JSON').click()
 const f=await (await dl).path()
 p.on('dialog',d=>d.accept())
 await p.getByText('Сбросить прогресс').click()
 assert.equal(await p.locator('.hero').getAttribute('data-boss'),'trojan')
 await p.click('[aria-label=Сохранение]')
 await p.setInputFiles('#upload',f)
 await p.waitForSelector('.hero[data-boss=menace]',{timeout:3500})
 assert.deepEqual(errors,[]);console.log('Migration, export, import OK')
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
