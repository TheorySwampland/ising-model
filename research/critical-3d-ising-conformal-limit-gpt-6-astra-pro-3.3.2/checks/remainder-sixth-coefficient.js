"use strict";
// Exact BigInt rational arithmetic. This file is a function body: (new Function(text))().
const abs=a=>a<0n?-a:a;
const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){const t=a%b;a=b;b=t;}return a;};
const Q=(n,d=1n)=>{if(!d)throw Error("zero denominator");if(!n)return {n:0n,d:1n};if(d<0n){n=-n;d=-d;}const k=gcd(n,d);return {n:n/k,d:d/k};};
const add=(a,b)=>{if(!a.n)return b;if(!b.n)return a;const g=gcd(a.d,b.d),x=a.d/g,y=b.d/g;return Q(a.n*y+b.n*x,x*b.d);};
const neg=a=>({n:-a.n,d:a.d}),sub=(a,b)=>add(a,neg(b));
const mul=(a,b)=>{if(!a.n||!b.n)return Q(0n);const g=gcd(a.n,b.d),h=gcd(b.n,a.d);return {n:(a.n/g)*(b.n/h),d:(a.d/h)*(b.d/g)};};
const div=(a,b)=>mul(a,Q(b.d,b.n));
const sq=a=>mul(a,a), scale=(a,k)=>mul(a,Q(BigInt(k)));
const cmp=(a,b)=>a.n*b.d-b.n*a.d;
const out=a=>a.n.toString()+"/"+a.d.toString();
const pc=x=>{let c=0;for(;x;x&=x-1)c++;return c;};
function construct(name,n,edges,r,s){
 const size=1<<n,models=Array(size),R=BigInt(r),S=BigInt(s),D=S*S-R*R;
 const checks={inducedDomains:size,HTSpinNormalizerIdentities:0,HTSpinPairIdentities:0,rootComponentNormalizations:0,rootPairSquaredIdentities:0,negativeActivities:0};
 for(let mask=0;mask<size;mask++){
  const vertices=Array.from({length:n},(_,i)=>i).filter(i=>mask&(1<<i));
  const es=edges.filter(([a,b])=>(mask&(1<<a))&&(mask&(1<<b)));
  const sums=Array(size).fill(0n);
  for(let bits=0;bits<(1<<es.length);bits++){
   let parity=0,w=1n;
   for(let j=0;j<es.length;j++){const [a,b]=es[j];if(bits&(1<<j)){parity^=(1<<a)|(1<<b);w*=R;}else w*=S;}
   sums[parity]+=w;
  }
  const spin=Array(size).fill(0n);
  for(let bits=0;bits<(1<<vertices.length);bits++){
   const sig=Array(n).fill(1);vertices.forEach((v,j)=>{if(bits&(1<<j))sig[v]=-1;});
   let w=1n;for(const[a,b]of es)w*=S+R*BigInt(sig[a]*sig[b]);spin[0]+=w;
   for(let i=0;i<vertices.length;i++)for(let j=i+1;j<vertices.length;j++){const a=vertices[i],b=vertices[j];spin[(1<<a)|(1<<b)]+=BigInt(sig[a]*sig[b])*w;}
  }
  const spinFactor=1n<<BigInt(vertices.length);
  if(spin[0]!==spinFactor*sums[0])throw Error("HT/spin Z mismatch");checks.HTSpinNormalizerIdentities++;
  for(let i=0;i<vertices.length;i++)for(let j=i+1;j<vertices.length;j++){const b=(1<<vertices[i])|(1<<vertices[j]);if(spin[b]!==spinFactor*sums[b])throw Error("HT/spin G mismatch");checks.HTSpinPairIdentities++;}
  let c=Q(sums[0]*sums[0],D**BigInt(es.length));
  const Z=c;
  if(mask){const zbit=mask&-mask;for(let U=(mask-1)&mask;U;U=(U-1)&mask){if(U&zbit)c=sub(c,mul(models[U].c,models[mask^U].Z));}}
  else c=Q(0n);
  if(c.n<0n){checks.negativeActivities++;throw Error("negative activity");}
  models[mask]={mask,vertices,sums,Z,c,components:[]};
  if(mask){
   for(let U=mask;U;U=(U-1)&mask){if(!models[U].c.n)continue;const p=div(mul(models[U].c,models[mask^U].Z),Z);models[mask].components.push({U,A:mask^U,p});}
   for(const z of vertices){
    let norm=Q(0n);for(const c of models[mask].components)if(c.U&(1<<z))norm=add(norm,c.p);
    if(cmp(norm,Q(1n)))throw Error("component normalization");checks.rootComponentNormalizations++;
   }
   for(let i=0;i<vertices.length;i++)for(let j=i+1;j<vertices.length;j++){
    const a=vertices[i],b=vertices[j],pair=(1<<a)|(1<<b);let hit=Q(0n);
    for(const c of models[mask].components)if((c.U&pair)===pair)hit=add(hit,c.p);
    const g=Q(sums[pair],sums[0]);if(cmp(hit,sq(g)))throw Error("root pair != G^2");checks.rootPairSquaredIdentities++;
   }
  }
 }
 return {name,n,edges,t:out(Q(R,S)),models,checks};
}
function profile(graph,label,f){
 const {n,models}=graph,size=models.length,rows=Array(size),weights=Array(size).fill(0n);
 let limited=0,violations=0,negativeB=0,minRatio=null,minMask=null,negativeCertificates=[];
 for(let mask=0;mask<size;mask++){
  const model=models[mask];let vn=0n;
  for(const a of model.vertices){weights[mask]+=BigInt(f[a]);vn+=BigInt(f[a]*f[a])*model.sums[0];}
  for(let i=0;i<model.vertices.length;i++)for(let j=i+1;j<model.vertices.length;j++){const a=model.vertices[i],b=model.vertices[j];vn+=2n*BigInt(f[a]*f[b])*model.sums[(1<<a)|(1<<b)];}
  const V=Q(vn,model.sums[0]),gamma=Array.from({length:n},()=>Q(0n));let psi=Q(0n);
  for(const {U,A,p} of model.components){
   const term=mul(p,sq(sub(V,rows[A].V)));
   for(const z of model.vertices)if(U&(1<<z))gamma[z]=add(gamma[z],term);
   psi=add(psi,scale(term,weights[U]));
  }
  let psiDirect=Q(0n),diag=Q(0n),lower=0n,support=0;
  for(const z of model.vertices){psiDirect=add(psiDirect,scale(gamma[z],f[z]));diag=add(diag,scale(gamma[z],f[z]*f[z]));lower+=BigInt(f[z])**6n;if(f[z])support++;if(cmp(gamma[z],Q(BigInt(f[z])**4n))<0n)throw Error("root diagonal loss lower bound");}
  if(cmp(psi,psiDirect))throw Error("Psi contraction mismatch");
  let B=scale(psi,weights[mask]),rootedB=Q(0n);
  for(const {U,A,p} of model.components)B=sub(B,scale(mul(p,rows[A].psi),weights[U]));
  for(const w of model.vertices)if(f[w]){
   let rem=Q(0n);for(const {U,A,p}of model.components)if(U&(1<<w))rem=add(rem,mul(p,rows[A].psi));
   rootedB=add(rootedB,scale(sub(psi,rem),f[w]));
  }
  if(cmp(B,rootedB))throw Error("B ordered-root contraction mismatch");
  if(cmp(diag,Q(lower))<0n)throw Error("diagonal sixth bound");
  if(support&&support<=4){limited++;const coeff=support<=3?Q(1n):Q(5n,8n);if(cmp(B,mul(coeff,diag))<0n){violations++;throw Error("known <=4-source bound violation");}}
  if(B.n<0n){negativeB++;negativeCertificates.push({mask,V:out(V),psi:out(psi),B:out(B),diag:out(diag)});}
  if(diag.n){const ratio=div(B,diag);if(minRatio===null||cmp(ratio,minRatio)<0n){minRatio=ratio;minMask=mask;}}
  rows[mask]={V,gamma,psi,B,diag,support};
 }
 const full=rows[size-1];
 return {label,weights:f,support:full.support,V:out(full.V),Psi:out(full.psi),B:out(full.B),diagonalS:out(full.diag),B_over_S:out(div(full.B,full.diag)),fullGamma:full.gamma.map(out),allInducedDomains:size,knownAtMostFourSourceBoundsChecked:limited,knownBoundViolations:violations,negativeInducedB:negativeB,minimumInducedB_over_S:{mask:minMask,ratio:out(minRatio)},negativeCertificates};
}
// One coefficient only: fixed repeated slot a=0 in K5, homogeneous t=1/5.
function coefficientMain(){
 const n=5,edges=[];for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)edges.push([a,b]);
 const graph=construct("K5",n,edges,1,5),terms=[];let difference=Q(0n);
 for(let k=0;k<=2;k++)for(let mask=0;mask<16;mask++){
  const f=[k,0,0,0,0];for(let j=0;j<4;j++)if(mask&(1<<j))f[j+1]=1;
  const integerWeight=([1,2,1][k])*(((6-k-pc(mask))%2)?-1:1);
  let B=Q(0n);
  if(k||mask){const result=profile(graph,"coefficient_term",f),parts=result.B.split("/");B=Q(BigInt(parts[0]),BigInt(parts[1]));}
  difference=add(difference,scale(B,integerWeight));
  terms.push({aMultiplicity:k,otherMask:mask,source:f,signedMultiplicity:integerWeight,B:out(B)});
 }
 const coefficient=div(difference,Q(2n));
 return {description:"One exact coefficient extraction, not a nonnegative-source value test: fixed physical slots (0,0,1,2,3,4) in K5 at homogeneous t=1/5. The 64 labelled-subset terms are merged into 48 distinct source vectors.",graph:"K5",vertices:5,edges,t:"1/5",physicalSlots:[0,0,1,2,3,4],targetMonomial:"f_0^2 f_1 f_2 f_3 f_4",degree:6,labelledSubsetTerms:64,distinctSourceVectors:48,kernelChecks:graph.checks,mixedDifference:out(difference),coefficient:out(coefficient),sign:coefficient.n<0n?"negative":coefficient.n>0n?"positive":"zero",interpretation:"A negative coefficient would not prove B(f)<0 for some f>=0. A positive coefficient does not prove any general coefficientwise or valuewise theorem.",terms};
}
return coefficientMain();
