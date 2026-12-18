const {chromium}=require('playwright');const {spawn}=require('child_process');const fs=require('fs');
const apps=(process.argv[2]||'structure,mix,layout,furnisher,archive,studio').split(',');
(async()=>{const b=await chromium.launch();const out='/mnt/project-files/tool-analyse/abbildungen/how';const idx=[];
for(const [i,a] of apps.entries()){const port=8880+i+(process.argv[2]?10:0);
 const srv=spawn('python3',['-m','http.server',String(port),'-d',`/tmp/st/app/apps/${a}/web/dist`],{stdio:'ignore'});
 await new Promise(r=>setTimeout(r,800));
 const p=await b.newPage({viewport:{width:1400,height:1000},deviceScaleFactor:2});
 p.on('pageerror',()=>{});
 await p.goto(`http://localhost:${port}/`);await p.waitForTimeout(2500);
 await p.evaluate(()=>{document.querySelectorAll('.sd-modal').forEach(e=>e.style.display='none');window.dispatchEvent(new CustomEvent('st-how-open'))});await p.waitForTimeout(1500);
 const els=await p.$$('.st-how-back figure, .st-how-back svg.st-sk-frame, .st-how-back svg.st-how-fig, [class*="st-how"] figure');
 fs.mkdirSync(`${out}/${a}`,{recursive:true});
 const seen=new Set();let n=0;
 for(const e of els){
  const info=await e.evaluate(el=>{ if(el.tagName.toLowerCase()==='svg'&&el.closest('figure'))return null;
    let s=el;let sec=null;while(s&&!sec){ let q=s;while(q&&!sec){ if(q.id&&q.id.startsWith('st-how-s'))sec=q; q=q.previousElementSibling;} s=s.parentElement;}
    const h=sec?(sec.querySelector('h2,h3')||sec).textContent.trim().slice(0,80):'';
    const cap=(el.querySelector&&el.querySelector('figcaption')||{}).textContent||el.getAttribute('aria-label')||(el.querySelector&&el.querySelector('svg[aria-label]')||{getAttribute:()=>''}).getAttribute('aria-label')||'';
    const r=el.getBoundingClientRect();return{h,cap:cap.trim(),w:r.width,ht:r.height,key:el.outerHTML.length+'|'+cap};});
  if(!info||info.w<60||info.ht<40||seen.has(info.key))continue;seen.add(info.key);
  n++;const f=`${a}/${String(n).padStart(2,'0')}.png`;
  await e.scrollIntoViewIfNeeded();await p.waitForTimeout(150);
  const tgt=(await e.evaluate(el=>el.tagName.toLowerCase()==='figure'&&!!el.querySelector('svg,img')))?await e.$('svg,img'):e;
  const svg=await tgt.evaluate(el=>{ if(el.tagName.toLowerCase()!=='svg')return null;
    const P=['fill','fill-opacity','stroke','stroke-width','stroke-opacity','stroke-dasharray','stroke-linecap','stroke-linejoin','opacity','font-size','font-family','font-weight','font-style','letter-spacing','text-anchor','dominant-baseline','display','visibility','paint-order','mix-blend-mode'];
    const vb=el.viewBox&&el.viewBox.baseVal&&el.viewBox.baseVal.width?el.viewBox.baseVal:null; const r=el.getBoundingClientRect();
    const vbw=vb?vb.width:r.width, ns=r.width/vbw;
    const c=el.cloneNode(true); const src=[el,...el.querySelectorAll('*')], dst=[c,...c.querySelectorAll('*')];
    const DEF='defs,pattern,clipPath,mask,marker,symbol';const keep=new Set();
    src.forEach((s,i)=>{if(s.closest(DEF)&&s!==el)keep.add(i)});
    const cls=new Set();keep.forEach(i=>(src[i].getAttribute('class')||'').split(/\s+/).filter(Boolean).forEach(x=>cls.add(x)));
    let css='';for(const sh of document.styleSheets){let rs;try{rs=sh.cssRules}catch(e){continue}for(const r of rs){if(r.selectorText&&[...cls].some(c=>r.selectorText.includes('.'+c)))css+=r.cssText+'\n'}}
    src.forEach((s,i)=>{if(keep.has(i))return;const cs=getComputedStyle(s),d=dst[i];let st='';let kk=ns;const nss=cs.getPropertyValue('vector-effect')==='non-scaling-stroke';try{const m=s.getScreenCTM&&s.getScreenCTM();if(m)kk=Math.hypot(m.a,m.b)}catch(e){};const ks=nss?1:kk;
      for(const p of P){let v=cs.getPropertyValue(p);if(!v)continue;
        if(p==='stroke-width'){const n=parseFloat(v);if(!isNaN(n)){v=(n*ks).toFixed(2)+'px';st+='vector-effect:non-scaling-stroke;'}}
        if(p==='stroke-dasharray'&&v!=='none'){v=v.split(/[ ,]+/).map(x=>(parseFloat(x)*ks).toFixed(1)).join(' ')}
        st+=p+':'+v+';'}
      if(s.tagName.toLowerCase()==='text'||s.tagName.toLowerCase()==='tspan'){d.setAttribute('data-fs',(parseFloat(cs.fontSize)*kk).toFixed(2))}
      d.removeAttribute('class');d.setAttribute('style',st);});
    if(css){const rs=getComputedStyle(document.documentElement);css=css.replace(/var\((--[a-z0-9-]+)[^)]*\)/g,(m,v)=>rs.getPropertyValue(v).trim()||m);const stl=document.createElementNS('http://www.w3.org/2000/svg','style');stl.textContent=css;c.insertBefore(stl,c.firstChild)}
    const cs=getComputedStyle(el);
    c.setAttribute('style',`background-color:${cs.backgroundColor};background-image:${cs.backgroundImage.replace(/"/g,"'")};background-size:${cs.backgroundSize};background-position:${cs.backgroundPosition}`);
    c.setAttribute('xmlns','http://www.w3.org/2000/svg');c.setAttribute('data-w',r.width.toFixed(1));c.setAttribute('data-h',r.height.toFixed(1));
    if(!vb)c.setAttribute('viewBox',`0 0 ${r.width} ${r.height}`);c.removeAttribute('width');c.removeAttribute('height');
    return c.outerHTML;});
  if(svg)fs.writeFileSync(`${out}/${f.replace('.png','.svg')}`,svg);
  try{await tgt.screenshot({path:`${out}/${f}`});idx.push({app:a,file:f,abschnitt:info.h,beschriftung:info.cap});}catch(err){n--;}
 }
 console.log(a,n,els.length);await p.close();srv.kill();
}
const old=fs.existsSync(`${out}/index.json`)?JSON.parse(fs.readFileSync(`${out}/index.json`)).filter(x=>!apps.includes(x.app)):[];fs.writeFileSync(`${out}/index.json`,JSON.stringify([...old,...idx],null,1));await b.close()})()
