function runFSCalibration(){
 function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){let c=a%b;a=b;b=c;}return a;}
 function Q(a,b=1n){a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero denominator");if(b<0n){a=-a;b=-b;}let g=gcd(a,b);return[a/g,b/g];}
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b));
 const mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),sq=a=>mul(a,a),C=n=>Q(n);
 const fmt=a=>a[0]+"/"+a[1],eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],ge=(a,b)=>a[0]*b[1]>=b[0]*a[1];
 const pc=n=>{let k=0;for(;n;n&=n-1)k++;return k;};
 function check(name,n,edges,f){
  const ALL=(1<<n)-1,spins=[],records=[],gamma=[],psi=[];
  let totalCases=0,totalSpinConfigurations=0;
  for(let A=0;A<=ALL;A++){
   const verts=Array.from({length:n},(_,i)=>i).filter(i=>A>>i&1),es=edges.filter(([u,v])=>(A>>u&1)&&(A>>v&1));
   let Z=0n,Vnum=0n;
   for(let t=0;t<(1<<verts.length);t++){
    let sig=Array(n).fill(0);verts.forEach((v,j)=>sig[v]=(t>>j&1)?1:-1);
    let weight=1n;for(const[u,v]of es)weight*=BigInt(2+sig[u]*sig[v]);
    let M=verts.reduce((s,v)=>s+f[v]*sig[v],0);Z+=weight;Vnum+=weight*BigInt(M*M);totalSpinConfigurations++;
   }
   spins[A]=Q(Vnum,Z);
   const E=es.length,closed=[];let loopZ=C(0);
   for(let p=0;p<(1<<E);p++){
    let boundary=0;for(let e=0;e<E;e++)if(p>>e&1)boundary^=(1<<es[e][0])|(1<<es[e][1]);
    if(!boundary){let w=Q(1n,2n**BigInt(pc(p)));closed.push({p,w});loopZ=add(loopZ,w);}
   }
   records[A]=[];let massSum=C(0);
   for(const p of closed)for(const q of closed){
    const forced=p.p|q.p,free=Array.from({length:E},(_,e)=>e).filter(e=>!(forced>>e&1));
    for(let o=0;o<(1<<free.length);o++){
     let support=forced;for(let j=0;j<free.length;j++)if(o>>j&1)support|=1<<free[j];
     let mass=mul(div(mul(p.w,q.w),sq(loopZ)),Q(3n**BigInt(free.length-pc(o)),4n**BigInt(free.length)));
     massSum=add(massSum,mass);totalCases++;
     let comp=Array(n).fill(0);
     for(const root of verts){
      let mask=1<<root,old=-1;
      while(mask!==old){old=mask;for(let e=0;e<E;e++)if(support>>e&1){
       const[u,v]=es[e];if(mask>>u&1)mask|=1<<v;if(mask>>v&1)mask|=1<<u;
      }}
      comp[root]=mask;
     }
     records[A].push({mass,comp});
    }
   }
   if(!eq(massSum,C(1)))throw Error("bad probability mass");
  }
  for(let A=0;A<=ALL;A++){
   gamma[A]=Array(n).fill(null).map(()=>C(0));psi[A]=C(0);
   for(const rec of records[A])for(let z=0;z<n;z++)if(A>>z&1)
    gamma[A][z]=add(gamma[A][z],mul(rec.mass,sq(sub(spins[A],spins[A&~rec.comp[z]]))));
   for(let z=0;z<n;z++)psi[A]=add(psi[A],mul(C(f[z]),gamma[A][z]));
  }
  let B=C(0),S=C(0),p4=C(0);
  for(let z=0;z<n;z++)S=add(S,mul(C(f[z]*f[z]),gamma[ALL][z]));
  for(const rec of records[ALL]){
   let row=C(0);for(let w=0;w<n;w++)row=add(row,mul(C(f[w]),sub(psi[ALL],psi[ALL&~rec.comp[w]])));
   B=add(B,mul(rec.mass,row));
   if(rec.comp[0]===ALL)p4=add(p4,rec.mass);
  }
  const p2=C(f.reduce((s,a)=>s+a*a,0));let e2=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)e2+=f[i]*f[j];
  const R=C(4*e2*f.reduce((p,a)=>p*a,1)),lower=sub(S,mul(R,p4)),bound=mul(Q(5,8),S);
  const sEventBound=mul(mul(p2,sq(spins[ALL])),p4),p2cubedP4=mul(mul(sq(p2),p2),p4);
  if(!ge(B,lower)||!ge(S,sEventBound)||!ge(sEventBound,p2cubedP4)||!ge(B,bound))throw Error("FS inequality failure");
  return{name,source:f,domains:ALL+1,spin_configurations:totalSpinConfigurations,
   full_current_cases:records[ALL].length,all_domain_current_cases:totalCases,
   V:fmt(spins[ALL]),Psi:fmt(psi[ALL]),Gamma:gamma[ALL].map(fmt),B:fmt(B),S:fmt(S),p4:fmt(p4),R:fmt(R),
   S_minus_Rp4:fmt(lower),five_eighths_S:fmt(bound),p2_V_squared_p4:fmt(sEventBound),p2_cubed_p4:fmt(p2cubedP4),all_checks:true};
 }
 return [
  check("uniform_diamond",4,[[0,1],[0,2],[2,1],[0,3],[3,1]],[1,1,1,1]),
  check("weighted_diamond",4,[[0,1],[0,2],[2,1],[0,3],[3,1]],[10,10,1,1]),
  check("cycle4_1234",4,[[0,1],[1,2],[2,3],[3,0]],[1,2,3,4])
 ];
}
