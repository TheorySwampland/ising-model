"use strict";
// Seven fixed exact rational fixtures for SM; no random sampling or current-count cutoff.
// All sources and repeated occurrences are handled through exact spin polynomials.

const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){const r=a%b;a=b;b=r;}return a;};
class Q { constructor(n,d=1n){n=BigInt(n);d=BigInt(d);if(d===0n)throw Error("zero denominator");if(d<0n){n=-n;d=-d;}const g=gcd(n,d);this.n=n/g;this.d=d/g;} add(x){x=qq(x);return new Q(this.n*x.d+x.n*this.d,this.d*x.d);} sub(x){x=qq(x);return new Q(this.n*x.d-x.n*this.d,this.d*x.d);} mul(x){x=qq(x);return new Q(this.n*x.n,this.d*x.d);} div(x){x=qq(x);return new Q(this.n*x.d,this.d*x.n);} sq(){return this.mul(this);} pow(k){let a=this,r=qq(1);while(k){if(k&1)r=r.mul(a);a=a.mul(a);k>>=1;}return r;} toString(){return this.d===1n?String(this.n):String(this.n)+"/"+String(this.d);} }
const qq=x=>x instanceof Q?x:new Q(x), sum=xs=>xs.reduce((a,b)=>a.add(b),qq(0));
function runGraph(n,edges,t,weights,wantHubMatrix=false){
 const f=weights.map(qq), full=(1<<n)-1, models=new Map();
 function model(mask){
  if(models.has(mask))return models.get(mask);
  const es=edges.filter(([a,b])=>(mask>>a&1)&&(mask>>b&1)), vertices=Array.from({length:n},(_,i)=>i).filter(i=>mask>>i&1);
  const m=es.length, high=[];
  let loop=qq(0);
  for(let k=0;k<(1<<m);k++){
   let parity=0,wt=qq(1);for(let e=0;e<m;e++)if(k>>e&1){const [a,b]=es[e];parity^=(1<<a)|(1<<b);wt=wt.mul(t);}
   if(parity===0){high.push({k,wt});loop=loop.add(wt);}
  }
  const partitions=new Map();
  for(const p of high)for(const q of high){
   const u=p.k|q.k; const paritywt=p.wt.mul(q.wt).div(loop.sq());
   for(let supp=u;supp<(1<<m);supp=(supp+1)|u){
    let wt=paritywt;
    for(let e=0;e<m;e++)if(!(u>>e&1))wt=wt.mul(supp>>e&1?t.sq():qq(1).sub(t.sq()));
    const parent=Array.from({length:n},(_,i)=>i);
    const find=x=>{while(parent[x]!==x)x=parent[x];return x;};
    for(let e=0;e<m;e++)if(supp>>e&1){const[a,b]=es[e];parent[find(a)]=find(b);}
    const cm=new Map();for(const i of vertices){const r=find(i);cm.set(r,(cm.get(r)||0)|(1<<i));}
    const cs=[...cm.values()].sort((a,b)=>a-b),key=cs.join(",");
    const old=partitions.get(key);if(old)old.prob=old.prob.add(wt);else partitions.set(key,{cs,prob:wt});
   }
  }
  if(sum([...partitions.values()].map(x=>x.prob)).toString()!=="1")throw Error("bad probability");
  let Z=qq(0),V=qq(0),m4=qq(0),F=Array.from({length:n},()=>qq(0)),Y=Array.from({length:n},()=>qq(0)),G=Array.from({length:n},()=>Array.from({length:n},()=>qq(0)));
  const a=qq(1).add(t).div(qq(1).sub(t));
  for(let s=0;s<(1<<vertices.length);s++){
   const spin=Array.from({length:n},()=>0);vertices.forEach((i,k)=>spin[i]=(s>>k&1)?1:-1);
   let wt=qq(1);for(const[i,j]of es)if(spin[i]===spin[j])wt=wt.mul(a);
   const X=sum(vertices.map(i=>f[i].mul(spin[i])));
   Z=Z.add(wt);V=V.add(wt.mul(X.sq()));m4=m4.add(wt.mul(X.pow(4)));
   for(const i of vertices){F[i]=F[i].add(wt.mul(X).mul(spin[i]));Y[i]=Y[i].add(wt.mul(X.pow(3)).mul(spin[i]));for(const j of vertices)G[i][j]=G[i][j].add(wt.mul(spin[i]*spin[j]));}
  }
  V=V.div(Z);m4=m4.div(Z);F=F.map(x=>x.div(Z));Y=Y.map(x=>x.div(Z));G=G.map(row=>row.map(x=>x.div(Z)));
  const D=V.sq().mul(3).sub(m4),q=F.map((x,i)=>V.mul(x).mul(3).sub(Y[i]));
  const res={mask,vertices,partitions:[...partitions.values()],V,F,q,D,G};models.set(mask,res);return res;
 }
 for(let mask=0;mask<=full;mask++)model(mask);
 function cleared(x,z){return x.partitions.map(p=>({prob:p.prob,other:model(x.mask^p.cs.find(c=>c>>z&1))}));}
 for(let mask=0;mask<=full;mask++){
  const x=model(mask);x.gamma=Array.from({length:n},()=>qq(0));x.LD=qq(0);
  for(const z of x.vertices){const ls=cleared(x,z);x.gamma[z]=sum(ls.map(({prob,other})=>prob.mul(x.V.sub(other.V).sq())));x.LD=x.LD.add(f[z].mul(sum(ls.map(({prob,other})=>prob.mul(x.D.sub(other.D))))));}
  x.Gamma=sum(x.vertices.map(z=>f[z].mul(x.gamma[z])));
  x.SC=sum(x.vertices.map(z=>f[z].mul(x.F[z]).mul(x.q[z]).mul(4))).sub(x.Gamma.mul(6));
  if(x.SC.sub(x.LD).n!==0n)throw Error("SC mismatch "+mask);
 }
 function evaluateDomain(H){
 let B=qq(0),C=qq(0),L2D=qq(0),first=qq(0),second=qq(0);
 for(const w of H.vertices){
  for(const{prob,other:A}of cleared(H,w)){
   B=B.add(f[w].mul(prob).mul(H.Gamma.sub(A.Gamma)));
   L2D=L2D.add(f[w].mul(prob).mul(H.LD.sub(A.LD)));
   C=C.add(f[w].mul(prob).mul(sum(H.vertices.map(z=>f[z].mul(H.F[z].sub(A.F[z])).mul(H.q[z].sub(A.q[z]))))));
  }
  for(const z of H.vertices){
   const lossq=sum(cleared(H,w).map(({prob,other:A})=>prob.mul(H.q[z].sub(A.q[z]))));
   first=first.add(f[z].mul(f[w]).mul(H.F[z]).mul(lossq).mul(4));
   second=second.add(f[z].mul(f[w]).mul(H.q[z]).mul(H.F[w]).mul(H.G[z][w]).mul(4));
  }
 }
 const rem=C.mul(4).add(B.mul(6)), maxF=H.F.reduce((a,b)=>a.sub(b).n>=0n?a:b,qq(0));
 if(first.add(second).sub(rem).sub(L2D).n!==0n)throw Error("R mismatch");
 return {B,C,L2D,first,second,maxF,rem};
 }
 const scores=new Map();for(let mask=0;mask<=full;mask++)scores.set(mask,evaluateDomain(model(mask)));
 const H=model(full);const {B,C,L2D,first,second,maxF,rem}=scores.get(full);
 const result={n,edges,t:t.toString(),f:weights,V:H.V.toString(),D:H.D.toString(),Fmax:maxF.toString(),B:B.toString(),C:C.toString(),R:rem.toString(),mean:H.LD.div(H.D).toString(),second:L2D.div(H.D).toString(),ratio:L2D.div(H.D).div(maxF.sq()).toString(),first:first.toString(),secondTerm:second.toString(),status:"exact rational; SC and SM10 matched on all induced subgraphs of this fixture"};
 if(wantHubMatrix)result.Bmatrix=H.vertices.map(z=>H.vertices.map(w=>H.gamma[z].sub(sum(cleared(H,w).map(({prob,other:A})=>prob.mul(A.gamma[z])))).toString()));
 return result;
}

function runAll(){
 return [
  runGraph(3,[[0,1],[1,2],[2,0]],new Q(1,2),[1,1,1]),
  runGraph(4,[[0,1],[0,2],[2,1],[0,3],[3,1]],new Q(1,2),[1,1,1,1]),
  runGraph(4,[[0,1],[0,2],[2,1],[0,3],[3,1]],new Q(1,2),[10,10,1,1]),
  runGraph(4,[[0,1],[1,2],[2,3],[3,0]],new Q(1,2),[1,2,3,4]),
  runGraph(4,[[0,1],[0,2],[2,1],[0,3],[3,1]],new Q(1,2),[1,1,0,0],true),
  runGraph(4,[[0,1],[0,2],[2,1],[0,3],[3,1]],new Q(1,10),[1,1,0,0],true),
  runGraph(4,[[0,1],[1,2],[2,3],[3,0]],new Q(1,2),[1,0,1,0],true)
 ];
}

console.log(JSON.stringify(runAll(),null,2));
