const {execFileSync}=require('node:child_process')
for(const name of ['classes','edge','qa','collection'])execFileSync(process.execPath,[require('node:path').join(__dirname,name+'.cjs')],{stdio:'inherit'})
