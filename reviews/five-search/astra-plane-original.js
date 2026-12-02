// Original Astra obstruction search core, followed by host replay assertions.
const V=[[1,0],[0,1],[1,1],[1,2],[1,3],[1,4]], ray=new Map();
for(let i=0;i<6;i++)for(let s=1;s<=4;s++)ray.set((s*V[i][0])%5+5*((s*V[i][1])%5),[i,s]);
const edges=Array.from({length:6},()=>[]);
const scalar=Array.from({length:25},(_,n)=>Array.from({length:4},(_,j)=>(Math.floor(n/5)+j*(n%5))%5));
const pc=Array.from({length:65536},(_,x)=>{let k=0;while(x){k++;x&=x-1}return k});
const states=Array.from({length:10},()=>[]);
for(let m=0;m<65536;m++){let done=0,ok=true;let root=false;
for(let q=1;q<25;q++){let row=scalar[q], t=0,shares=false;
for(let j=0;j<4;j++){let s=row[j];if(s)t|=1<<(4*j+s-1);else shares=true}
if((m&t)===t){if(shares||(t&done)){ok=false;break;}done|=t;}}
if(ok)states[pc[m]].push([m,done]);}
const four=Array.from({length:6},()=>[]);
for(let a=0;a<25;a++)for(let d=0;d<25;d++){
let ax=a%5,ay=Math.floor(a/5),dx=d%5,dy=Math.floor(d/5);
if((ax*dy-ay*dx)%5===0)continue;
let e=Array(6).fill(0);for(let j=0;j<4;j++){let[r,s]=ray.get((ax+j*dx)%5+5*((ay+j*dy)%5)); e[r]=1<<(4*j+s-1);}
let active=e.map((x,j)=>x?j:-1).filter(j=>j>=0);
edges[active[3]].push(e);if(active[2]===2)four[active[3]].push(e);}
const maxSize=new Uint8Array(65536);for(let s=0;s<=9;s++)for(let [m] of states[s])maxSize[m]=s;
for(let i=0;i<16;i++)for(let m=0;m<65536;m++)if(m>>i&1)maxSize[m]=Math.max(maxSize[m],maxSize[m^1<<i]);
function forbidden(i,p,q,r){let f=0;for(let e of four[i])if((p[0]&e[0])&&(q[0]&e[1])&&(r[0]&e[2])&&((p[1]&e[0])||(q[1]&e[1])||(r[1]&e[2])))f|=e[i];return f;}

function xform(m,b,g,flip){let t=0;for(let k=1;k<=4;k++)for(let s=1;s<=4;s++)if(m&1<<(4*(k-1)+s-1)){let pos,sc;if(flip){pos=(g*k*k*k)%5;sc=(b*s*k*k*k)%5;}else{pos=g*k%5;sc=b*s%5;}t|=1<<(4*(pos-1)+sc-1);}return t;}
function repr(m){for(let b=1;b<=4;b++)for(let g=1;g<=4;g++)for(let f=0;f<2;f++)if(xform(m,b,g,f)<m)return false;return true;}


// Normalize directions by all invertible linear substitutions of the plane.
let perms=[];
for(let a=0;a<5;a++)for(let b=0;b<5;b++)for(let c=0;c<5;c++)for(let d=0;d<5;d++)if((a*d-b*c)%5){
 let perm=V.map(([x,y])=>ray.get((a*x+b*y)%5+5*((c*x+d*y)%5))[0]);
 if(!perms.some(p=>String(p)===String(perm)))perms.push(perm);
}
let profiles=(goal)=>{let reps=new Set();function rec(arr,sum){if(arr.length===6){if(sum===goal){reps.add(perms.map(p=>p.map(i=>arr[i]).join('')).sort()[0]);}return;}
for(let s=Math.max(0,goal-sum-9*(5-arr.length));s<=Math.min(9,goal-sum);s++)rec([...arr,s],sum+s);}
rec([],0);return [...reps];};
const U=Array.from({length:6},()=>[]);
const sets4=[];
for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)for(let k=j+1;k<6;k++)for(let l=k+1;l<6;l++){let ix=[i,j,k,l];
 let E=edges[l].filter(e=>ix.every(t=>e[t]));if(E.length!==32)throw "edge count";
 let col=[];for(let n=0;n<4;n++){let dir=ix[n],bits=new Int32Array(16);
 for(let t=0;t<32;t++){let m=E[t][dir];bits[31-Math.clz32(m)]|=1<<t;}
 let w=new Int32Array(65536);
 for(let m=1;m<65536;m++)w[m]=w[m&(m-1)]|bits[31-Math.clz32(m&-m)];
 let bins=new Uint16Array(1024);for(let t=0;t<4;t++)for(let m=1;m<256;m++)bins[t*256+m]=bins[t*256+(m&(m-1))]|E[t*8+(31-Math.clz32(m&-m))][dir];
 col.push([dir,w,bins]);}
 sets4.push({ix,col,E});}
const rootStates=states.map(arr=>arr.filter(([m])=>repr(m)));
const matches=new Int32Array(65536).fill(-1);
for(let arr of states)for(let [m,h] of arr)matches[m]=h;
function img(t,w){return t[w&255]|t[256+(w>>>8&255)]|t[512+(w>>>16&255)]|t[768+(w>>>24)];}
const allowCache=new Map();
function getStates(s,ban){let key=s*65536+ban,ret=allowCache.get(key);if(ret)return ret;
let arr=states[s];if((1<<(16-pc[ban]))<arr.length){ret=[];let bits=65535^ban;for(let m=bits;;m=(m-1)&bits){if(pc[m]===s&&matches[m]>=0)ret.push([m,matches[m]]);if(!m)break;}}
else ret=arr.filter(p=>!(p[0]&ban));allowCache.set(key,ret);return ret;}
function runProfile(rep,breakOnWitness=true){const size=rep.split('').map(Number),order=[0,1,2,3,4,5].sort((a,b)=>size[b]-size[a]);
const ix=Object.fromEntries(order.map((r,j)=>[r,j])),masks=new Int32Array(6),used=new Int32Array(6);
let qs=Array.from({length:6},()=>Array.from({length:6},()=>[]));
for(let t=0;t<6;t++)for(let i=t;i<6;i++)for(let {col} of sets4){let last=col.find(c=>ix[c[0]]===i);if(!last)continue;let other=col.filter(c=>c!==last);if(!other.every(c=>ix[c[0]]<t))continue;let [a,b,c]=other;qs[t][i].push([a[0],a[1],b[0],b[1],c[0],c[1],last[2]]);}
let nodes=Array(7).fill(0),firstHit=null;
function dfs(t){nodes[t]++;if(t===6){
 let occupied=used.slice();
 for(let {col,E} of sets4){let z=col.reduce((z,[d,w])=>z&w[masks[d]],-1);
 while(z){let k=31-Math.clz32(z&-z),e=E[k];for(let d of order){if(occupied[d]&e[d])return false;occupied[d]|=e[d];}z&=z-1;}
 }firstHit=Array.from(masks);return breakOnWitness;}
 let choices=t?states[size[order[t]]]:rootStates[size[order[0]]];
 let badUsed=0;
 if(t>=3)for(let i=t;i<6;i++){let ban=0,hit=0;
 for(let [da,wa,db,wb,dc,wc,lookup] of qs[t][i]){
 let w=wa[masks[da]]&wb[masks[db]]&wc[masks[dc]];let touch=wa[used[da]]|wb[used[db]]|wc[used[dc]];
 ban|=img(lookup,w&touch);let hh=img(lookup,w);ban|=hh&hit;hit|=hh;}
 let s=size[order[i]];if(maxSize[65535^ban]<s)return false;
 if(i===t){choices=getStates(s,ban);if(!choices.length)return false;badUsed=hit;}
 }
 let d=order[t];for(let [m,u] of choices)if(!(u&badUsed)){masks[d]=m;used[d]=u;if(dfs(t+1))return true;}
 return false;}
 let found=dfs(0);return {rep,found,firstHit,nodes};}

const found = [];
for (const profile of profiles(50)) {
  const outcome = runProfile(profile);
  if (outcome.found) found.push(outcome);
}
if (found.length) throw new Error("Found a legal 50-point subset: " + JSON.stringify(found));
console.log("All", profiles(50).length, "profiles of size 50 excluded.");
