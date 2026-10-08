"use strict";
// PA: exact averaged calibration of the fixed ten-vertex PO graph.
// Q arithmetic is reused from the read frozen SM driver; no sampling or count cutoff.

const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){const r=a%b;a=b;b=r;}return a;};
class Q { constructor(n,d=1n){n=BigInt(n);d=BigInt(d);if(d===0n)throw Error("zero denominator");if(d<0n){n=-n;d=-d;}const g=gcd(n,d);this.n=n/g;this.d=d/g;} add(x){x=qq(x);return new Q(this.n*x.d+x.n*this.d,this.d*x.d);} sub(x){x=qq(x);return new Q(this.n*x.d-x.n*this.d,this.d*x.d);} mul(x){x=qq(x);return new Q(this.n*x.n,this.d*x.d);} div(x){x=qq(x);return new Q(this.n*x.d,this.d*x.n);} sq(){return this.mul(this);} pow(k){let a=this,r=qq(1);while(k){if(k&1)r=r.mul(a);a=a.mul(a);k>>=1;}return r;} toString(){return this.d===1n?String(this.n):String(this.n)+"/"+String(this.d);} }
const qq=x=>x instanceof Q?x:new Q(x), sum=xs=>xs.reduce((a,b)=>a.add(b),qq(0));

function run(){
 const n=10,full=(1<<n)-1,f=[1,1,0,0,1,1,1,1,1,1];
 const edges=[[0,1],[0,2],[2,1],[0,3],[3,1],[2,4],[2,5],[2,6],[3,7],[3,8],[3,9]];
 const d=new Q(1,10),t=new Q(99,100),eps=new Q(1,10000);
 const ts=[d,t,t,t,t,eps,eps,eps,eps,eps,eps],m=edges.length;
 const same=(a,b)=>{if(a.sub(b).n!==0n)throw Error("exact mismatch");};
 const core=[];
 for(let A=0;A<16;A++){
  const vs=Array.from({length:4},(_,i)=>i).filter(i=>A>>i&1);
  const es=edges.slice(0,5).map((e,j)=>[...e,ts[j]]).filter(([a,b])=>(A>>a&1)&&(A>>b&1));
  let z=qq(0),G=Array.from({length:4},()=>Array.from({length:4},()=>qq(0)));
  for(let bits=0;bits<(1<<vs.length);bits++){
   const sp=Array(4).fill(0);vs.forEach((i,j)=>sp[i]=bits>>j&1?1:-1);
   let wt=qq(1);for(const[a,b,u]of es)wt=wt.mul(qq(1).add(u.mul(sp[a]*sp[b])));
   z=z.add(wt);for(const a of vs)for(const b of vs)G[a][b]=G[a][b].add(wt.mul(sp[a]*sp[b]));
  }
  G=G.map(row=>row.map(x=>x.div(z)));let z2=z.div(1<<vs.length).sq();
  for(const[a,b,u]of es)z2=z2.div(qq(1).sub(u.sq()));
  core[A]={G,z2,vs};
 }
 const Z=[],V=[],mass=[],leafFactor=qq(1).div(qq(1).sub(eps.sq()));
 for(let A=0;A<=full;A++){
  const co=core[A&15],a=[qq(A&1?1:0),qq(A&2?1:0),qq(0),qq(0)];
  let noise=qq(0),k=0;mass[A]=0;
  for(let i=0;i<n;i++)if(A>>i&1)mass[A]+=f[i];
  for(let i=4;i<n;i++)if(A>>i&1){
   const parent=i<7?2:3;
   if(A>>parent&1){a[parent]=a[parent].add(eps);noise=noise.add(qq(1).sub(eps.sq()));k++;}
   else noise=noise.add(1);
  }
  let v=noise;for(const i of co.vs)for(const j of co.vs)v=v.add(a[i].mul(a[j]).mul(co.G[i][j]));
  V[A]=v;Z[A]=co.z2.mul(leafFactor.pow(k));
 }
 // Independent direct spin sums check every induced-domain V and current partition square.
 let spinCases=0;
 for(let A=0;A<=full;A++){
  const vs=Array.from({length:n},(_,i)=>i).filter(i=>A>>i&1);
  const es=edges.map((e,j)=>[...e,ts[j]]).filter(([a,b])=>(A>>a&1)&&(A>>b&1));
  let z=qq(0),v=qq(0);
  for(let bits=0;bits<(1<<vs.length);bits++){
   const sp=Array(n).fill(0);let X=0;vs.forEach((i,j)=>{sp[i]=bits>>j&1?1:-1;X+=f[i]*sp[i];});
   let wt=qq(1);for(const[a,b,u]of es)wt=wt.mul(qq(1).add(u.mul(sp[a]*sp[b])));
   z=z.add(wt);v=v.add(wt.mul(X*X));spinCases++;
  }
  v=v.div(z);let z2=z.div(1<<vs.length).sq();for(const[a,b,u]of es)z2=z2.div(qq(1).sub(u.sq()));
  same(v,V[A]);same(z2,Z[A]);
 }
 // Exact connected double-vacuum intrinsic activities.
 const c=Array(full+1);c[0]=qq(0);
 for(let A=1;A<=full;A++){
  const anchor=A&-A;let value=Z[A];
  for(let S=(A-1)&A;S;S=(S-1)&A)if(S&anchor)value=value.sub(c[S].mul(Z[A^S]));
  if(value.n<0n)throw Error("negative activity");c[A]=value;
 }
 const Psi=Array(full+1);Psi[0]=qq(0);let rootChecks=0,weightedChecks=0;
 for(let A=1;A<=full;A++){
  let value=qq(0),density=qq(0);const rootMass=Array.from({length:n},()=>qq(0));
  for(let S=A;S;S=(S-1)&A){
   const prob=c[S].mul(Z[A^S]).div(Z[A]);
   for(let z=0;z<n;z++)if(S>>z&1)rootMass[z]=rootMass[z].add(prob);
   density=density.add(prob.mul(mass[S]));
   value=value.add(prob.mul(mass[S]).mul(V[A].sub(V[A^S]).sq()));
  }
  for(let z=0;z<n;z++)if(A>>z&1){same(rootMass[z],qq(1));rootChecks++;}
  same(density,qq(mass[A]));weightedChecks++;Psi[A]=value;
 }
 let B=Psi[full].mul(mass[full]);
 for(let S=full;S;S=(S-1)&full)B=B.sub(c[S].mul(Z[full^S]).div(Z[full]).mul(mass[S]).mul(Psi[full^S]));
 // Independent current law: two even parity graphs plus exact independent support padding.
 const high=[];let loop=qq(0);
 for(let bits=0;bits<(1<<m);bits++){
  let parity=0,wt=qq(1);
  for(let e=0;e<m;e++)if(bits>>e&1){parity^=(1<<edges[e][0])|(1<<edges[e][1]);wt=wt.mul(ts[e]);}
  if(parity===0){high.push({bits,wt});loop=loop.add(wt);}
 }
 const parts=new Map();let supportCases=0;
 for(const p of high)for(const q of high){
  const u=p.bits|q.bits,parityWeight=p.wt.mul(q.wt).div(loop.sq());
  for(let supp=u;supp<(1<<m);supp=(supp+1)|u){
   let wt=parityWeight;supportCases++;
   for(let e=0;e<m;e++)if(!(u>>e&1))wt=wt.mul(supp>>e&1?ts[e].sq():qq(1).sub(ts[e].sq()));
   const parent=Array.from({length:n},(_,i)=>i),find=x=>{while(parent[x]!==x)x=parent[x];return x;};
   for(let e=0;e<m;e++)if(supp>>e&1)parent[find(edges[e][0])]=find(edges[e][1]);
   const groups=new Map();for(let i=0;i<n;i++){const r=find(i);groups.set(r,(groups.get(r)||0)|(1<<i));}
   const cs=[...groups.values()].sort((a,b)=>a-b),key=cs.join(",");
   if(parts.has(key))parts.get(key).prob=parts.get(key).prob.add(wt);else parts.set(key,{cs,prob:wt});
  }
 }
 const integrand=cs=>{
  let value=qq(0);
  for(const S of cs){
   const L=V[full].sub(V[full^S]);value=value.add(L.sq().mul(mass[S]**2));
   for(const T of cs)if(T!==S){
    const J=V[full].sub(V[full^S]).sub(V[full^T]).add(V[full^(S|T)]);
    value=value.add(J.mul(V[full].sub(V[full^(S|T)])).mul(mass[S]*mass[T]));
   }
  }return value;
 };
 let norm=qq(0),directB=qq(0),directPsi=qq(0),negativeProbability=qq(0),negativeContribution=qq(0),positiveContribution=qq(0),negativePartitions=0;
 for(const{cs,prob}of parts.values()){
  const I=integrand(cs);norm=norm.add(prob);directB=directB.add(prob.mul(I));
  for(const S of cs)directPsi=directPsi.add(prob.mul(mass[S]).mul(V[full].sub(V[full^S]).sq()));
  if(I.n<0n){negativePartitions++;negativeProbability=negativeProbability.add(prob);negativeContribution=negativeContribution.sub(prob.mul(I));}
  else positiveContribution=positiveContribution.add(prob.mul(I));
 }
 same(norm,qq(1));same(directB,B);same(directPsi,Psi[full]);same(positiveContribution.sub(negativeContribution),B);
 let minimum=null,minimizers=[];
 for(let A=0;A<full;A++){
  const diff=Psi[full].sub(Psi[A]);
  if(minimum===null||diff.sub(minimum).n<0n){minimum=diff;minimizers=[A];}
  else if(diff.sub(minimum).n===0n)minimizers.push(A);
 }
 if(B.n<=0n||minimum.n<=0n)throw Error("fixed-graph sign mismatch");
 return {
  graph:{vertexOrder:["a","b","z","w","z1","z2","z3","w1","w2","w3"],edges,tangents:ts.map(String),f},
  scope:"one finite inhomogeneous ferromagnetic graph; no general averaged sign or critical-cubic estimate",
  inducedDomains:full+1,spinConfigurations:spinCases,positiveConnectedActivities:c.filter(x=>x.n>0n).length,
  rootNormalizationChecks:rootChecks,weightedDensityChecks:weightedChecks,
  parityGraphs:high.length,orderedParitySupportCases:supportCases,distinctPartitions:parts.size,totalProbability:String(norm),
  Vfull:String(V[full]),currentPartitionSquare:String(Z[full]),weightedGamma:String(Psi[full]),
  BfromRecursion:String(B),BfromPartitions:String(directB),Bpositive:B.n>0n,
  POpartition:[3,116,904],POintegrand:String(integrand([3,116,904])),
  negativePartitions,negativeProbability:String(negativeProbability),negativeContribution:String(negativeContribution),positiveContribution:String(positiveContribution),
  minimumWeightedDomainLoss:String(minimum),minimizingMasks:minimizers,removedVertexSets:minimizers.map(A=>Array.from({length:n},(_,i)=>i).filter(i=>!(A>>i&1))),
  assertions:"all induced-domain V and Z0^2 independently matched direct spin sums; every rooted component law normalized; weighted density sums to retained source mass; connected recursion and exact parity/support average agree"
 };
}
console.log(JSON.stringify(run(),null,2));
