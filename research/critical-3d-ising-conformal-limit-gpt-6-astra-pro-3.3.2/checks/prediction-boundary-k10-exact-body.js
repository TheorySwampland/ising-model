return function exactComplete(n,p=1n,q=10n) {
 const abs=x=>x<0n?-x:x;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){let r=a%b;a=b;b=r;}return a;};
 class F {constructor(a,b=1n){if(b===0n)throw Error("zero denominator");if(b<0n){a=-a;b=-b;}const g=gcd(a,b);this.a=a/g;this.b=b/g;}
 add(o){if(!(o instanceof F))o=new F(o);return new F(this.a*o.b+o.a*this.b,this.b*o.b);}
 neg(){return new F(-this.a,this.b);}sub(o){return this.add(o.neg());}
 mul(o){if(!(o instanceof F))o=new F(o);return new F(this.a*o.a,this.b*o.b);}
 div(o){return new F(this.a*o.b,this.b*o.a);}
 str(){return this.a.toString()+"/"+this.b.toString();}}
 const C=(a,b)=>{if(b<0||b>a)return 0n;b=Math.min(b,a-b);let x=1n;for(let j=1;j<=b;j++)x=x*BigInt(a-j+1)/BigInt(j);return x;};
 const W=[new F(1n)], V=[new F(0n)], rawZ=[1n], B=[new F(0n)], m4=[new F(0n)];
 for(let m=1;m<=n;m++){let z=0n,v=0n,v4=0n;const e=m*(m-1)/2;
  for(let j=0;j<=m;j++){const d=j*(m-j),ww=C(m,j)*(q+p)**BigInt(e-d)*(q-p)**BigInt(d),M=BigInt(2*j-m);z+=ww;v+=ww*M*M;v4+=ww*M**4n;}
  rawZ[m]=z;W[m]=new F(z*z,4n**BigInt(m)*(q*q-p*p)**BigInt(e));V[m]=new F(v,z);m4[m]=new F(v4,z);
  let b=W[m].mul(V[m]);for(let k=1;k<m;k++)b=b.sub(B[k].mul(W[m-k]).mul(C(m,k)));B[m]=b;
 }
 const Q=[], P=[];let sum=new F(0n),EL=new F(0n),EP=new F(0n);
 const e=n*(n-1)/2;
 for(let k=1;k<=n;k++){Q[k]=B[k].mul(W[n-k]).mul(C(n,k)).div(W[n].mul(V[n]));sum=sum.add(Q[k]);
  let pk=new F(0n);const m=n-k;
  for(let j=0;j<=k;j++){let a=0n,b=0n;for(let l=0;l<=m;l++){const u=j+l,d=u*(n-u),ww=C(m,l)*(q+p)**BigInt(e-d)*(q-p)**BigInt(d);a+=ww;b+=ww*BigInt(2*u-n);}
   pk=pk.add(new F(C(k,j)*b*b,rawZ[n]*a));
  }
  P[k]=pk;EP=EP.add(Q[k].mul(P[k]));EL=EL.add(Q[k].mul(V[n].sub(V[n-k])));
 }
 const delta=new F(3n).mul(V[n]).mul(V[n]).sub(m4[n]).div(new F(2n).mul(V[n]).mul(V[n]));
 let avoid=new F(0n);for(let k=1;k<=n;k++)for(let l=1;l<=n-k;l++)avoid=avoid.add(Q[k].mul(Q[l]).mul(new F(C(n-k,l),C(n,l))));
 const theta=new F(1n).sub(avoid), Pi=EP.div(V[n]), b=Pi.sub(delta),s=theta.sub(Pi),gap=b.sub(delta.mul(new F(p,q)));
 const exact={n,p:p.toString(),q:q.toString(),Qsum:sum.str(),delta:delta.str(),Pi:Pi.str(),Theta:theta.str(),b:b.str(),s:s.str(),gap:gap.str(),identity:EL.div(V[n]).sub(delta).str(),
 checks:{gapGT13over1000:gap.sub(new F(13n,1000n)).a>0n,gapLT14over1000:gap.sub(new F(14n,1000n)).a<0n,bPositive:b.a>0n,sPositive:s.a>0n,Qnonnegative:Q.slice(1).every(x=>x.a>=0n)}};
 return exact;
};