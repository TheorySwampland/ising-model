function runTSCalibration(){
 function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){let c=a%b;a=b;b=c;}return a;}
 function Q(a,b=1n){a=BigInt(a);b=BigInt(b);if(!b)throw Error("zero denominator");if(b<0n){a=-a;b=-b;}let g=gcd(a,b);return[a/g,b/g];}
 const add=(a,b)=>Q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
 const neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b));
 const mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]);
 const div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]);
 const sq=a=>mul(a,a),C=n=>Q(n),fmt=a=>a[0]+"/"+a[1],eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 const pc=n=>{let k=0;for(;n;n&=n-1)k++;return k;};
 function check(name,n,edges,f,A){
  const cache=new Map();
  function spin(mask){
   if(cache.has(mask))return cache.get(mask);
   const vertices=Array.from({length:n},(_,i)=>i).filter(i=>mask>>i&1);
   const es=edges.filter(([u,v])=>(mask>>u&1)&&(mask>>v&1));
   let Z=0n,N=0n,nums=Array.from({length:n},()=>Array(n).fill(0n));
   for(let t=0;t<(1<<vertices.length);t++){
    const sig=Array(n).fill(0);vertices.forEach((v,j)=>sig[v]=(t>>j&1)?1:-1);
    let w=1n;for(const [u,v]of es)w*=BigInt(2+sig[u]*sig[v]);
    let M=vertices.reduce((s,v)=>s+f[v]*sig[v],0);Z+=w;N+=w*BigInt(M*M);
    for(const u of vertices)for(const v of vertices)nums[u][v]+=w*BigInt(sig[u]*sig[v]);
   }
   const out={V:Q(N,Z),G:nums.map(row=>row.map(x=>Q(x,Z)))};cache.set(mask,out);return out;
  }
  const es=edges.filter(([u,v])=>(A>>u&1)&&(A>>v&1)),E=es.length;
  const closed=[];let Zloop=C(0);
  for(let p=0;p<(1<<E);p++){
   let boundary=0;for(let e=0;e<E;e++)if(p>>e&1){const[u,v]=es[e];boundary^=(1<<u)|(1<<v);}
   if(!boundary){let weight=Q(1n,2n**BigInt(pc(p)));closed.push({p,weight});Zloop=add(Zloop,weight);}
  }
  const data=spin(A);let total=C(0),gamma=C(0),p3=C(0),eg=C(0),eg2=C(0),records=0;
  for(const p of closed)for(const q of closed){
   let forced=p.p|q.p,free=Array.from({length:E},(_,e)=>e).filter(e=>!(forced>>e&1));
   const parityMass=div(mul(p.weight,q.weight),sq(Zloop));
   for(let o=0;o<(1<<free.length);o++){
    let support=forced;for(let j=0;j<free.length;j++)if(o>>j&1)support|=1<<free[j];
    const bern=Q(3n**BigInt(free.length-pc(o)),4n**BigInt(free.length));
    const mass=mul(parityMass,bern);total=add(total,mass);records++;
    let component=1,old=-1;
    while(old!==component){old=component;for(let e=0;e<E;e++)if(support>>e&1){
     const[u,v]=es[e];if(component>>u&1)component|=1<<v;if(component>>v&1)component|=1<<u;
    }}
    const remain=A&~component,loss=sub(data.V,spin(remain).V);
    gamma=add(gamma,mul(mass,sq(loss)));
    if((component&7)===7)p3=add(p3,mass);
    const gc=spin(remain).G[1][2];eg=add(eg,mul(mass,gc));eg2=add(eg2,mul(mass,sq(gc)));
   }
  }
  const u=data.G[0][1],v=data.G[0][2],g=data.G[1][2],x=C(f[0]),y=C(f[1]),z=C(f[2]);
  const ss=add(mul(y,u),mul(z,v)),a0=add(sq(x),mul(C(2),mul(x,ss)));
  let form=add(sq(a0),mul(C(2),mul(a0,sq(ss))));
  form=add(form,add(mul(sq(sq(y)),sq(u)),mul(sq(sq(z)),sq(v))));
  form=add(form,mul(C(4),mul(mul(mul(sq(y),y),z),mul(g,sq(u)))));
  form=add(form,mul(C(4),mul(mul(y,mul(sq(z),z)),mul(g,sq(v)))));
  form=add(form,mul(mul(sq(y),sq(z)),sub(mul(C(8),mul(g,mul(u,v))),mul(C(2),p3))));
  if(!eq(total,C(1))||!eq(gamma,form)||!eq(eg,sub(g,mul(u,v)))||!eq(eg2,sub(sq(g),p3)))throw Error("identity failure");
  return{name,n,domain_mask:A,source:f,current_cases:records,spin_domains:cache.size,
   pair_correlations:{u:fmt(u),v:fmt(v),g:fmt(g)},p3:fmt(p3),Eg_C:fmt(eg),Eg_C_squared:fmt(eg2),
   direct_Gamma:fmt(gamma),TS13:fmt(form),all_checks:true};
 }
 return[
  check("triangle_123",3,[[0,1],[0,2],[1,2]],[1,2,3],7),
  check("diamond_2340_full",4,[[0,1],[0,2],[2,1],[0,3],[3,1]],[2,3,4,0],15),
  check("diamond_2340_delete_d",4,[[0,1],[0,2],[2,1],[0,3],[3,1]],[2,3,4,0],7)
 ];
}
