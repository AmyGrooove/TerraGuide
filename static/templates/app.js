const paths={map:'M3 5l6-3 6 3 6-3v17l-6 3-6-3-6 3z M9 2v17 M15 5v17',box:'M3 7l9-5 9 5v11l-9 4-9-4z M3 7l9 5 9-5M12 12v10 M7 5l9 5',spark:'M12 2l2.5 7.5L22 12l-7.5 2.5L12 22l-2.5-7.5L2 12l7.5-2.5z',book:'M12 6Q8 3 2 4v15q6-1 10 2 4-3 10-2V4q-6-1-10 2v15',save:'M4 3h13l4 4v14H3V3z M8 3v6h8V3M7 21v-8h10v8',target:'M21 12a9 9 0 1 1-18 0 9 9 0 1 1 18 0 M12 1v5M12 18v5M1 12h5m12 0h5M12 12h.1',search:'M18 10a8 8 0 1 1-16 0 8 8 0 1 1 16 0 M16 16l6 6',sword:'M4 20l5-5m-4-4 8 8M8 14L18 4l4-1-1 5-10 9',check:'M4 12l5 5L20 6',menu:'M3 5h18M3 12h18M3 19h18',scroll:'M6 4h13q3 0 3 4h-5V7q0-3 3-3M17 8v11q0 3-3 3H5q-3 0-3-5h11q0 5 3 5M5 17V7q0-3 3-3M8 9h6M8 13h5',shield:'M12 2l9 4v5q0 7-9 11-9-4-9-11V6zM8 12l3 3 5-6',right:'M5 12h14m-6-6 6 6-6 6',gift:'M3 10h18v11H3zM2 6h20v4H2zM12 6v15M12 6C3 6 6-3 12 6c9 0 6-9 0 0'};
Object.assign(paths,{home:'M3 3h7v7H3z M14 3h7v7h-7z M3 14h7v7H3z M14 14h7v7h-7z',chevron:'M6 9l6 6 6-6',external:'M14 4h6v6m0-6L9 15M10 5H5v14h14v-5',gem:'M3 9l5-6h8l5 6-9 12L3 9z M3 9h18M8 3l4 18 4-18'})
function landscape(){
 const c=$('sky');if(!c)return;const ctx=c.getContext('2d'),w=c.width=440,h=c.height=108;let seed=29;
 const rnd=()=>((seed=seed*16807%2147483647)/2147483647),rect=(x,y,a,b,color)=>{ctx.fillStyle=color;ctx.fillRect(x|0,y|0,a|0,b|0)};
 const g=ctx.createLinearGradient(0,0,0,95);g.addColorStop(0,'#121d37');g.addColorStop(.6,'#344e74');g.addColorStop(1,'#61908b');rect(0,0,w,h,g);
 for(let i=0;i<130;i++){let x=rnd()*w,y=rnd()*64;rect(x,y,1,1,'#a4cee4');if(i%14===0){rect(x-1,y,3,1,'#a4cee4');rect(x,y-1,1,3,'#e1f4ff')}}
 for(let y=-10;y<=10;y++){let r=Math.round(Math.sqrt(105-y*y)*c.clientHeight/c.clientWidth*w/h);rect(267-r,25+y,r*2,1,'#f3d9a1')}
 for(let a=0;a<3;a++){
 let y=63;for(let x=0;x<w;x++){let t=59+a*15+10*Math.sin(x/17+a*2)+7*Math.cos(x/10+1);y+=Math.sign(t-y)+rnd()*2-1;
 rect(x,y,1,h,['#344864','#203849','#122a35'][a]);
 if(a&&rnd()<.19){let l=6+rnd()*18;let col=a===1?'#203849':'#122a35';rect(x,y-l,1,l+3,col);for(let j=1;j<l;j++){let r=(j/4-(j%5)/3)|0;rect(x-r,y-l+j,r*2+1,1,col)}}
 }}
 for(let x=1;x<w;x+=5+rnd()*9){let l=10+Math.abs(x-345)*.14+rnd()*17;for(let j=0;j<l;j++){let r=Math.max(0,(j/4-j%7*.45)|0);rect(x-r,111-l+j,r*2+1,1,'#0e202b')}}
}

