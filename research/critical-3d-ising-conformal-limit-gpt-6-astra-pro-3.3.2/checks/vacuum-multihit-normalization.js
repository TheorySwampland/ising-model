"use strict";
const gcd=(a,b)=>{a=a<0n?-a:a;while(b){const c=a%b;a=b;b=c;}return a;};
const rat=(a,b)=>{const d=gcd(a,b);return (a/d).toString()+"/"+(b/d).toString();};
function partitionDistribution(n,edges,parameters,deleted=-1){
  const div=Array(n).fill(0), occupied=[], partitions=new Map(); let total=0n, leaves=0, allowed=0;
  function rec(j,w){
    if(j===edges.length){leaves++;if(div.some(x=>x!==0))return;allowed++;const p=Array.from({length:n},(_,i)=>i);
      const root=x=>{while(p[x]!==x)x=p[x];return x;};for(const i of occupied){const[a,b]=edges[i];p[root(a)]=root(b);}
      const masks=Array(n).fill(0);for(let i=0;i<n;i++)masks[root(i)]|=1<<i;const key=masks.filter(Boolean).sort((a,b)=>a-b).join(",");partitions.set(key,(partitions.get(key)||0n)+w);total+=w;return;
    }
    if(j===deleted){rec(j+1,w);return;}
    const [a,b]=edges[j],r=BigInt(parameters[j][0]),s=BigInt(parameters[j][1]);
    const states=[[0,0,s*s-r*r],[0,1,r*r],[1,1,r*s],[2,1,r*r],[3,1,r*s]];
    for(const[q,open,num]of states){if(!num)continue;div[a]=(div[a]+q)%4;div[b]=(div[b]+4-q)%4;if(open)occupied.push(j);rec(j+1,w*num);if(open)occupied.pop();div[a]=(div[a]+4-q)%4;div[b]=(div[b]+q)%4;}
  }rec(0,1n);return{total,partitions,leaves,allowed};
}
function hit(d,x,T){let a=0n;for(const[key,w]of d.partitions){const c=key.split(",").map(Number).find(mask=>mask&(1<<x));if(c&T)a+=w;}return a;}
function main(){
const edges=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]];
const cases=[
["uniform_half",edges.map(()=>[1,2])],
["uniform_tenth",edges.map(()=>[1,10])],
["uniform_ninetenths",edges.map(()=>[9,10])],
["strong_internal",[[9,10],[1,2],[1,2],[1,2],[1,2],[1,2]]],
["weak_internal",[[1,100],[1,2],[1,2],[1,2],[1,2],[1,2]]],
["strong_targets",[[1,2],[1,10],[1,10],[1,10],[1,10],[9,10]]],
["asymmetric_1",[[9,10],[1,100],[1,2],[1,2],[1,100],[9,10]]],
["asymmetric_2",[[1,100],[9,10],[1,2],[1,2],[9,10],[1,100]]]
];
const rows=[];let negatives=0,comparisons=0;
for(const[name,params]of cases){const full=partitionDistribution(4,edges,params);let min=null,first=null;
for(let e=0;e<edges.length;e++){const del=partitionDistribution(4,edges,params,e);
for(let x=0;x<4;x++)for(let T=1;T<16;T++){if(T&(1<<x))continue;const a=hit(full,x,T),b=hit(del,x,T),num=a*del.total-b*full.total,den=full.total*del.total;comparisons++;if(num<0n)negatives++;
if(min===null||num*min.den<min.num*den){min={num,den};first={edge:edges[e],x,T,full:rat(a,full.total),deleted:rat(b,del.total),difference:rat(num,den)};}
}}
rows.push({name,parameters:params,partitions:full.partitions.size,allowedFiveStateArrays:full.allowed,minimum:first});
}
return{description:"Exact five-state full source-free residue/support enumeration; difference = full minus edge-deleted hitting probability.",edges,comparisons,negativeComparisons:negatives,rows};
}

function highTemperature(n,edges,params,deleted=-1){
 const sums=Array(1<<n).fill(0n), keep=edges.map((_,i)=>i).filter(i=>i!==deleted);
 for(let mask=0;mask<(1<<keep.length);mask++){
  let boundary=0,w=1n;
  for(let j=0;j<keep.length;j++){const e=keep[j],[a,b]=edges[e],[r,s]=params[e];if(mask&(1<<j)){boundary^=(1<<a)|(1<<b);w*=BigInt(r);}else w*=BigInt(s);}
  sums[boundary]+=w;
 }return sums;
}
const rows=main().rows,edges=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]];
let normalizerChecks=0,pairChecks=0,rawCases=0;
for(const row of rows)for(let del=-1;del<6;del++){
 const d=partitionDistribution(4,edges,row.parameters,del);
 const hs=highTemperature(4,edges,row.parameters,del);rawCases++;
 if(d.total!==hs[0]*hs[0])throw Error("normalizer mismatch "+row.name+" "+del);normalizerChecks++;
 for(let a=0;a<4;a++)for(let b=a+1;b<4;b++){
  const h=hit(d,a,1<<b),corr=hs[(1<<a)|(1<<b)];
  if(h*hs[0]*hs[0]!==corr*corr*d.total)throw Error("pair mismatch");pairChecks++;
 }
}
return {description:"Independent high-temperature Ising even-subgraph and two-source sums verify original five-state normalizers and every singleton connection. No extra parameter cases.",rawCases,normalizerChecks,pairChecks,result:"all exact integer identities passed"};
