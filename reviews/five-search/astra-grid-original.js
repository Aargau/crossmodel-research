// Exact grid generator and rational solver from the Astra obstruction delegate.
function graphs(){let cs=[];function perm(p,m){if(p.length==5){let a=Array(32);for(let t=0;t<32;t++){let k=0;for(let j=0;j<5;j++)if(t>>j&1)k|=1<<p[j];a[t]=k;}cs.push(a);return;}for(let j=0;j<5;j++)if(!(m>>j&1))perm([...p,j],m|1<<j);}perm([],0);let keys=new Set();let reps=[];function search(ar,min){if(ar.length<5){for(let i=min;i<=31;i++)search([...ar,i],i);return;}let k=ar.reduce((a,b)=>32*a+b,0);if(keys.has(k))return;reps.push(k);for(let p of cs)keys.add(ar.map(t=>p[t]).sort((a,b)=>a-b).reduce((a,b)=>32*a+b,0));}search([],0);return reps;}
function vexact(code,r=1560n,cap=1253n){let rows=Array.from({length:5},(_,j)=>code>>(5*(4-j))&31);let E=[];for(let i=0;i<5;i++)for(let j=0;j<5;j++)if(rows[i]>>j&1)E.push([i,j]);let n=E.length,gr=E.map(([i,j],a)=>E.map(([k,l],b)=>a==b?4n:i!=k&&j!=l?1n:0n));let best=null,inv=0,pos=0,ok=0;
for(let miss=0;miss<n;miss++){
 let A=gr.map((z,l)=>l==miss?Array(n).fill(1n).concat([r]):z.concat([cap]));let last=1n,j=0;
 for(;j<n-1;j++){if(!A[j][j]){let u=j+1;while(u<n&&!A[u][j])u++;if(u==n)break;[A[u],A[j]]=[A[j],A[u]];}let pv=A[j][j];for(let i=j+1;i<n;i++)for(let k=j+1;k<=n;k++)A[i][k]=(A[i][k]*pv-A[i][j]*A[j][k])/last;last=pv;}if(j!=n-1||!A[n-1][n-1])continue;inv++;
 let den=A[n-1][n-1];if(den<0n)den=-den;let y=Array(n).fill(0n);for(let i=n-1;i>=0;i--){let z=A[i][n]*den;for(let j=i+1;j<n;j++)z-=A[i][j]*y[j];y[i]=z/A[i][i];}if(y.some(z=>z<=0n))continue;pos++;let slack=cap*den-gr[miss].reduce((a,z,i)=>a+z*y[i],0n);if(slack<0n)continue;ok++;let num=slack*y[miss],d2=den*den;if(!best||num*best[1]<best[0]*d2)best=[num,d2,miss];
}return [best,inv,pos,ok,n];}
const reps = graphs();
let answer = null;
let systems = 0;
for (const code of reps) {
    const [b, invertible] = vexact(code);
    systems += invertible;
    if (b && (!answer || b[0]*answer[1] < answer[0]*b[1])) answer = b;
}
if (!answer) throw new Error("no candidate vertices");
const r = 1560n;
const comparisonNumerator = r*(1249n*3124n-2496n*(r-1n));
if (answer[0]*3124n <= comparisonNumerator*answer[1]) throw new Error("no contradiction");
console.log("grid support representatives", reps.length, "invertible systems", systems);
console.log("minimum deficit", Number(answer[0])/Number(answer[1]), "expected", Number(comparisonNumerator)/3124);
