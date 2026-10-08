"use strict";
// Exact test of one fully weighted partition integrand, not its expectation.
// Route A integrates leaves analytically; Route B enumerates eight spin domains.

const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){const r=a%b;a=b;b=r;}return a;};
class Q { constructor(n,d=1n){n=BigInt(n);d=BigInt(d);if(d===0n)throw Error("zero denominator");if(d<0n){n=-n;d=-d;}const g=gcd(n,d);this.n=n/g;this.d=d/g;} add(x){x=qq(x);return new Q(this.n*x.d+x.n*this.d,this.d*x.d);} sub(x){x=qq(x);return new Q(this.n*x.d-x.n*this.d,this.d*x.d);} mul(x){x=qq(x);return new Q(this.n*x.n,this.d*x.d);} div(x){x=qq(x);return new Q(this.n*x.d,this.d*x.n);} sq(){return this.mul(this);} pow(k){let a=this,r=qq(1);while(k){if(k&1)r=r.mul(a);a=a.mul(a);k>>=1;}return r;} toString(){return this.d===1n?String(this.n):String(this.n)+"/"+String(this.d);} }
const qq=x=>x instanceof Q?x:new Q(x), sum=xs=>xs.reduce((a,b)=>a.add(b),qq(0));

const d=new Q(1,10), t=new Q(99,100), eps=new Q(1,10000);
const edges=[[0,1],[0,2],[2,1],[0,3],[3,1],[2,4],[2,5],[2,6],[3,7],[3,8],[3,9]];
const tangent=[d,t,t,t,t,...Array.from({length:6},()=>eps)];
const weights=[1,1,0,0,1,1,1,1,1,1];
const parts=[3,116,904], masses=[2,3,3], full=1023;
// Vertex order: a,b,z,w,z1,z2,z3,w1,w2,w3.
// Deleted-part order: empty,U,S,U+S,T,U+T,S+T,U+S+T.

function analyticVariances(){
 const t2=t.sq(),t4=t2.sq(),e2=eps.sq();
 const g2=d.add(t2.mul(2)).add(d.mul(t4)).div(qq(1).add(d.mul(t2).mul(2)).add(t4));
 const g1=d.add(t2).div(qq(1).add(d.mul(t2)));
 const c=t.div(qq(1).add(t2)),p2=c.mul(qq(1).add(g2)),p1=c.mul(qq(1).add(g1));
 const k2=c.sq().mul(2).mul(qq(1).add(g2));
 const V=qq(8).add(g2.mul(2)).add(eps.mul(p2).mul(24)).add(e2.mul(12)).add(e2.mul(k2).mul(18));
 const vS=qq(5).add(g1.mul(2)).add(eps.mul(p1).mul(12)).add(e2.mul(6));
 const vU=qq(6).add(e2.mul(12)),vUS=qq(3).add(e2.mul(6)),vST=qq(2).add(d.mul(2));
 return [V,vU,vS,vUS,vS,vUS,vST,qq(0)];
}

let spinConfigurations=0;
function directVariance(mask){
 const vertices=Array.from({length:10},(_,i)=>i).filter(i=>mask>>i&1);
 let Z=qq(0),V=qq(0);
 for(let si=0;si<(1<<vertices.length);si++){
  spinConfigurations++;
  const spin=Array(10).fill(0);
  vertices.forEach((a,k)=>spin[a]=(si>>k&1)?1:-1);
  let wt=qq(1);
  for(let e=0;e<edges.length;e++){
   const[a,b]=edges[e];
   if(spin[a]&&spin[b]&&spin[a]===spin[b])
    wt=wt.mul(qq(1).add(tangent[e]).div(qq(1).sub(tangent[e])));
  }
  const X=weights.reduce((a,v,i)=>a+v*spin[i],0);
  Z=Z.add(wt);V=V.add(wt.mul(X*X));
 }
 return V.div(Z);
}

function integrand(values){
 let I=qq(0);
 for(let i=0;i<3;i++){
  const Li=values[0].sub(values[1<<i]);
  I=I.add(Li.sq().mul(masses[i]*masses[i]));
  for(let j=0;j<3;j++)if(i!==j){
   const Lj=values[0].sub(values[1<<j]);
   const Lij=values[0].sub(values[(1<<i)|(1<<j)]);
   const Jij=Li.add(Lj).sub(Lij);
   I=I.add(Jij.mul(Lij).mul(masses[i]*masses[j]));
  }
 }
 return I;
}

function run(){
 spinConfigurations=0;
 const A=analyticVariances();
 const B=Array.from({length:8},(_,removed)=>{
  let mask=full;for(let k=0;k<3;k++)if(removed>>k&1)mask^=parts[k];
  return directVariance(mask);
 });
 for(let i=0;i<8;i++)if(A[i].sub(B[i]).n!==0n)throw Error("variance mismatch "+i);
 const IA=integrand(A),IB=integrand(B);
 if(IA.sub(IB).n!==0n)throw Error("integrand mismatch");
 if(IA.n>=0n)throw Error("expected strict negativity");
 return{
  vertices:["a","b","z","w","z1","z2","z3","w1","w2","w3"],
  edges,tangent:tangent.map(x=>x.toString()),weights,
  partition:[["a","b"],["z","z1","z2","z3"],["w","w1","w2","w3"]],
  masses,deletedPartOrder:["empty","U","S","U+S","T","U+T","S+T","U+S+T"],
  routeA:A.map(x=>x.toString()),routeB:B.map(x=>x.toString()),
  integrandA:IA.toString(),integrandB:IB.toString(),spinConfigurations,
  status:"Exact agreement and strict negative integrand. No averaged B or R sign computed."
 };
}

console.log(JSON.stringify(run(),null,2));
