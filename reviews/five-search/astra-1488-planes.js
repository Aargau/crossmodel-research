// Original Astra plane and SAT routines, followed by explicit host replay assertions.

const md=x=>(x%5+5)%5;
const pop=Array.from({length:65536},(_,i)=>i.toString(2).replace(/0/g,'').length);
let dirs=[[1,0],[1,1],[1,2],[1,3],[1,4],[0,1]],ind=Array(25);
for(let l=0;l<6;l++)for(let s=1;s<5;s++){let [x,y]=dirs[l];ind[md(s*x)+5*md(s*y)]=[l,s-1];}
function cell(p,j){const [l,a]=ind[p];return [l,j*4+a]}
function xy(a,d,j){return md(a%5+j*(d%5))+5*md((a/5|0)+j*(d/5|0))}
function edges2(){let ed=[];for(let a=0;a<25;a++)for(let d=0;d<25;d++) {
 let r=[0,1,2,3].map(j=>xy(a,d,j));if(r.includes(0))continue;
 let cs=r.map(cell);if(new Set(cs.map(([l])=>l)).size===4)ed.push(cs);
}return ed;}
function radialMasks(cap=4){
 let out=[];
 for(let m=0;m<65536;m++){
  let cols=[0,1,2,3].map(j=>1+2*((m>>(4*j))&15));if(cols.some(b=>pop[b]>cap))continue;
  let used=[0,0,0,0],bad=false,e=0;
  for(let a=0;a<5;a++)for(let h=0;h<5;h++){
   let r=[0,1,2,3].map(j=>(a+j*h)%5);
   if(!r.every((v,j)=>cols[j]>>v&1))continue;
   if(r.some((v,j)=>used[j]>>v&1)){bad=true;break}
   r.forEach((v,j)=>used[j]|=1<<v);e++;
  }
  if(!bad)out.push([m,pop[m],e]);
 }return out;
}

function planeClauses(nofull=true){
 const cl=edges2();
 if(nofull)for(let j=0;j<4;j++)for(let l=0;l<6;l++)for(let b=1;b<5;b++){
  const [u,v]=dirs[l],a=u?5*b:b;
  cl.push(Array.from({length:5},(_,s)=>cell(xy(a,u+5*v,s),j)));
 }
 return cl;
}


function satRun(n,clauses,domains,limit,ini=1,opts={}){
 const start=Date.now(),deadline=start+limit*1000;let cl=[],watch=Array.from({length:2*n},()=>[]),trail=[],at=0,levels=[],val=new Int8Array(2*n),level=new Int32Array(n),reason=new Int32Array(n),activity=new Float64Array(n),phase=new Uint8Array(n),seen=new Uint8Array(n),inc=1,rand=ini,conf=0,branch=0,phaseRestarts=0,resNext=128;
 const rng=()=>((rand=(Math.imul(rand,1664525)+1013904223)>>>0)/4294967296);
 for(let i=0;i<n;i++){phase[i]=rng()<0.3?1:0;activity[i]=rng()}
 function add(ls){
  let id=cl.length;cl.push(ls);
  if(ls.length>=2){watch[ls[0]].push(id);watch[ls[1]].push(id)}
  return id;
 }
 function put(l,id){
  if(val[l]!==0)return val[l]>0;
  val[l]=1;val[l^1]=-1;
  reason[l>>1]=id;level[l>>1]=levels.length;trail.push(l);phase[l>>1]=l&1;return true;
 }
 for(let c of clauses){
  const id=add([...c]);if(c.length===0 || c.length===1&&!put(c[0],id))return {status:'unsat',conf}
 }
 function booleanProp(){
  while(at<trail.length){
   let f=trail[at++]^1,w=watch[f];
   for(let j=0;j<w.length;){
    const id=w[j],c=cl[id];if(c[0]===f){c[0]=c[1];c[1]=f}const o=c[0];
    if(val[o]>0){j++;continue}
    let i=2;while(i<c.length&&val[c[i]]<0)i++;
    if(i<c.length){
     c[1]=c[i];c[i]=f;watch[c[1]].push(id);w[j]=w[w.length-1];w.pop();
    }else if(!put(o,id))return id;
    else j++;
   }
  }
  return -1;
 }
 const ac=Array.from({length:domains.length},()=>[-1,-1]);
 function blockProp(){
  for(let g=0;g<domains.length;g++){
   const ds=domains[g];if(!ds)continue;
   let one=0,zero=0;
   for(let b=0;b<16;b++){let a=val[(g*16+b)*2];if(a>0)one|=1<<b;else if(a<0)zero|=1<<b;}
   if(ac[g][0]===one&&ac[g][1]===zero)continue;
   ac[g][0]=one;ac[g][1]=zero;
   let allo=65535,any=0,num=0;
   for(let i=0;i<ds.length;i++){
    let m=ds[i];if((m&zero)||(m&one)!==one)continue;num++;any|=m;allo&=m;
   }
   function explain(l){
    let sol1=one,sol0=zero;const skip=l<0?0:(1<<((l>>1)%16));
    if(l>=0){if(l&1)sol1|=skip;else sol0|=skip}
    for(let b=0;b<16;b++){const bit=1<<b;if(bit===skip||!((sol1|sol0)&bit))continue;
     let q1=sol1&~bit,q0=sol0&~bit,ok=false;
     for(let m of ds)if(!(m&q0)&&(m&q1)===q1){ok=true;break}
     if(!ok){sol1=q1;sol0=q0}
    }
    let ls=l>=0?[l]:[];
    for(let b=0;b<16;b++)if((1<<b)!==skip && ((sol1|sol0)>>b&1))ls.push((g*16+b)*2+((sol1>>b)&1));
    return add(ls);
   }
   if(!num)return explain(-1);
   let forced=(allo|(~any))&~(one|zero)&65535;
   for(let t=forced;t;t&=t-1){
    let b=31-Math.clz32(t&-t),lit=(g*16+b)*2+((any>>b&1)^1),cid=explain(lit);put(lit,cid);
   }
  }
  return -1;
 }
 function back(l){
  if(l===levels.length)return;let i=levels[l];
  for(let k=i;k<trail.length;k++){let z=trail[k];val[z]=val[z^1]=0}
  for(let q of ac){q[0]=q[1]=-1}trail.length=i;at=Math.min(at,i);levels.length=l;
 }
 while(true){
  let cid=booleanProp();
  if(cid<0){cid=blockProp();if(cid<0&&at<trail.length)continue}
  if(cid>=0){
   conf++;if((conf&255)===0&&Date.now()>deadline)return {status:'timeout',conf,branch,cls:cl.length,secs:(Date.now()-start)/1000};
   if(levels.length===0)return {status:'unsat',conf,branch,secs:(Date.now()-start)/1000};
   let learnt=[-1],count=0,idx=trail.length-1,v=-1,l=-1,touched=[],bc=0;
   do{
    for(let h of cl[cid]){
     let w=h>>1;if(w===v||seen[w]||level[w]===0)continue;
     seen[w]=1;touched.push(w);activity[w]+=inc;
     if(level[w]===levels.length)count++;else learnt.push(h);
    }
    if(count===0){
      let hi=0;for(let h of cl[cid])hi=Math.max(hi,level[h>>1]);if(hi===0)return {status:'unsat',conf,branch};
      throw Error('bad conflict '+[hi,levels.length]);
    }
    while(!seen[trail[idx]>>1])idx--;
    l=trail[idx--];v=l>>1;seen[v]=0;cid=reason[v];count--;
   }while(count>0);
   learnt[0]=l^1;
   for(let w of touched)seen[w]=0;
   for(let i=1;i<learnt.length;i++)if(level[learnt[i]>>1]>bc){bc=level[learnt[i]>>1];[learnt[1],learnt[i]]=[learnt[i],learnt[1]];}
   back(bc);put(learnt[0],add(learnt));inc*=1.035;
   if(inc>1e100){inc*=1e-100;for(let i=0;i<n;i++)activity[i]*=1e-100}
   if(conf>=resNext){back(0);phaseRestarts++;resNext+=Math.floor(100*Math.pow(1.08,Math.min(40,phaseRestarts)))}
  }else{
   let v=-1;for(let i=0;i<n;i++)if(!val[i*2]&&(v<0||activity[i]>activity[v]))v=i;
   if(v<0)return {status:'sat',assignment:Array.from({length:n},(_,i)=>Number(val[i*2]>0)),conf,branch,secs:(Date.now()-start)/1000};
   branch++;levels.push(trail.length);put(v*2+phase[v],-1);
  }
 }
}

function runplane(ds,opt={},sec=2){
 let cl=planeClauses(true).map(c=>c.map(([l,k])=>2*(16*l+k)+1));
 for(let gp=0;gp<6;gp++)for(let m of bad)cl.push(Array.from({length:16},(_,i)=>i).filter(i=>m>>i&1).map(i=>2*(16*gp+i)+1));
 for(let [g,m] of (opt.fix||[]))for(let i=0;i<16;i++)cl.push([2*(16*g+i)+((m>>i&1)^1)]);
 return satRun(96,cl,ds,sec,opt.seed||1,opt);
}

function maskActions(){
 let acts=[];
 for(let w=0;w<5;w++)for(let c=0;c<5;c++)for(let u=0;u<5;u++)for(let v=0;v<5;v++){
  if(md(c*u-v*w)===0)continue;
  let p=[];for(let j=0;j<4;j++){
   let den=md(w*j+c);if(!den)break;
   let k=md((u*j+v)*[0,1,3,2,4][den]);if(k===4)break;
   for(let s=1;s<=4;s++)p[4*k+s-1]=4*j+md(s*den)-1;
  }
  if(p.filter(x=>x!==undefined).length===16)acts.push(p);
 }
 return acts;
}
function act(m,p){let n=0;for(let b=0;b<16;b++)if(m>>b&1)n|=1<<p[b];return n;}
function sc(m,k){let n=0;for(let j=0;j<4;j++)for(let s=1;s<=4;s++)if(m>>(4*j+s-1)&1)n|=1<<(4*j+md(k*s)-1);return n}
function norm(m){return Math.min(...[1,2,3,4].map(i=>sc(m,i)))}
function prepCases(raw){
 let acts=maskActions(),dom=raw.map(z=>z[0]),data=dom.map(m=>[m,Math.min(...acts.map(p=>act(m,p))),norm(m)]);
 let types=[...new Set(data.map(z=>z[1]))].sort((a,b)=>a-b);
 let pairs=[];
 for(let t1 of types){
  let stab=acts.filter(p=>norm(act(t1,p))===norm(t1));
  for(let [m,t2,n] of data){
   if(t2<t1||m!==n||m>Math.min(...stab.map(p=>norm(act(m,p)))))continue;
   pairs.push([t1,m,t2]);
  }
 }
 return {types,pairs,data};
}

function diffCases(A,B,eqtype=false){
 let acts=maskActions(),bd=B.map(z=>[z[0],Math.min(...acts.map(p=>act(z[0],p))),norm(z[0])]);
 let at=[...new Set(A.map(z=>Math.min(...acts.map(p=>act(z[0],p)))))].sort((a,b)=>a-b);
 let pairs=[];
 for(let a of at){let stab=acts.filter(p=>norm(act(a,p))===norm(a));for(let [b,t,n] of bd)if(b===n&&b===Math.min(...stab.map(p=>norm(act(b,p))))&&(!eqtype||t>=a))pairs.push([a,b,t]);}
 return {pairs,bd,at};
}

function matchingClauses(){
 let ap=Array.from({length:4},()=>Array.from({length:25},()=>[]));
 let edges=[],pts=[];
 for(let a=0;a<25;a++)for(let d=0;d<25;d++){
  let r=[0,1,2,3].map(j=>xy(a,d,j)),t=[];
  for(let j=0;j<4;j++){if(r[j]){let [l,k]=cell(r[j],j);t.push(16*l+k)}ap[j][r[j]].push(edges.length)}
  edges.push(t);pts.push(r);
 }
 let cons=planeClauses(true).slice(480).map(c=>c.map(([l,k])=>16*l+k));
 for(let buckets of ap)for(let ids of buckets)for(let i=0;i<ids.length;i++)for(let j=0;j<i;j++){
  let c=[...new Set([...edges[ids[i]],...edges[ids[j]]])];cons.push(c);
 }
 return cons;
}
function mkFixedClauses(cons,a,b){
 let cl=[],seen=new Set();for(let c of cons){
  let n=[],skip=false;
  for(let i of c){
   if(i<32){if(!((i<16?a:b)>>(i%16)&1)){skip=true;break}}else n.push(i);
  }
  if(skip)continue;if(n.length<=5){const key=n.slice().sort((a,b)=>a-b).join(',');if(seen.has(key))continue;seen.add(key)}
  cl.push(n.map(i=>2*i+1));
 }
 return cl;
}
const allMasks=radialMasks();
const legal=new Uint8Array(65536);
for (const [mask] of allMasks) legal[mask]=1;
const bad=[];
for (let m=0;m<65536;m++) if (!legal[m]) {
  let minimal=true;
  for (let x=m;x;x&=x-1) if (!legal[m^(x&-x)]) minimal=false;
  if (minimal) bad.push(m);
}
const eights=allMasks.filter(z=>z[1]===8);
const sevens=allMasks.filter(z=>z[1]===7);
const slotCount=Number(process.argv[2]);
if (![47,48].includes(slotCount)) throw new Error('Pass 47 or 48');
const cases=slotCount===48 ? prepCases(eights) : diffCases(sevens,eights);
const cons=slotCount===48 ? matchingClauses() : null;
const pool=slotCount===48 ? cases.data : cases.bd;
if(cases.pairs.length !== (slotCount===48 ? 2227 : 14912)) throw new Error('Unexpected symmetry orbit count');
let conflicts=0;
for (const [a,b,t] of cases.pairs){
  const d=pool.filter(z=>z[1]>=t).map(z=>z[0]);
  const domains=[[a],[b],d,d,d,d];
  const o=slotCount===48 ? satRun(96,mkFixedClauses(cons,a,b),domains,30) : runplane(domains,{},30);
  if(o.status!=='unsat') throw new Error(JSON.stringify([a,b,t,o.status]));
  conflicts+=o.conf;
}
console.log({slotCount, cases:cases.pairs.length, conflicts});
