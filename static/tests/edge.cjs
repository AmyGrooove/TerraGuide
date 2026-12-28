const {chromium}=require('playwright-core'),assert=require('node:assert/strict'),path=require('node:path')
;(async()=>{
 const b=await chromium.launch({channel:'msedge',args:['--disable-background-networking']})
 try{
 for(const file of ['base','classes']){
 const ctx=await b.newContext({offline:true,viewport:{width:320,height:680}}),p=await ctx.newPage(),errors=[]
 p.on('pageerror',e=>errors.push(e.message))
 await p.goto(require('node:url').pathToFileURL(path.resolve(__dirname,'../../terraria-guide-'+file+'.html')).href)
 let report=await p.evaluate(()=>{
 const issues=[]
 const test=name=>{if(document.body.scrollWidth>innerWidth)issues.push([name,document.body.scrollWidth])}
 for(let k of O){state.kills=O.slice(0,O.indexOf(k));tab('home');test(k);tab('route');test('route '+k)}
 tab('book');document.querySelector('details').open=true;test('book')
 tab('boost');test('boost')
 mark('mutant',true);tab('home');if(now()!==undefined||!document.querySelector('.empty'))issues.push('final')
 mark('mutant',false);if(now()!=='mutant')issues.push('undo')
 return issues})
 console.log(file,report);assert.deepEqual(report,[]);assert.deepEqual(errors,[]);await ctx.close()
 }
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
