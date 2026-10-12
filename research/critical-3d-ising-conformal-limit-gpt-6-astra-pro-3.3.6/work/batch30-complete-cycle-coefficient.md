# Every finite cycle: native-domain coefficients and the free-exterior baseline

Unit **Ising 3.3.6**. Author: **/root/peer_survey_early**, with **/root** participating in development. Date: **2026-10-12 UTC**. This is a new complete author manuscript for nonauthor review, separate from every earlier GC, CE, BG and TH freeze.

**Outcome.** For every finite simple cycle with arbitrary finite nonnegative original strengths, every root pair and every two even test sets, the original two-replica covariance of the symmetrized native free-\(2J\) root kernel with the even-even test is nonnegative. We prove a stronger algebraic statement on the entire four-dimensional box whose lower coordinates are the corresponding original, rather than doubled, products. This resolves all sixteen tight endpoint signs in the GC reduction. For a nonnegative source on the cycle, it also proves the finite physical-exterior free-baseline comparison, with the exact original pair normalization.

The new result concerns a finite cycle and extensions whose induced graph on the selected vertices is that same cycle, with its internal strengths fixed. It is not monotonicity between two arbitrary already modified exterior laws. No general overlapping-cycle core, full critical cubic Gaussian retained fraction, positive Binder amount or non-Gaussian conformal scaling limit is proved. The original problem remains **OPEN**.

## 1. Actual original replicas, native sectors and the exact coefficient

Let \(G=(V,E)\) be a finite simple cycle. Fix finite original strengths \(J_e\ge0\), zero field and free boundary. Write
\[
 \mu(\sigma)=Z^{-1}\exp\left(\sum_{e=xy\in E}J_e\sigma_x\sigma_y\right),
 \quad \mathbb P=\mu\otimes\mu,\quad
 \eta_x=\sigma_x\sigma'_x,\quad D=\{x:\eta_x=-1\}.
 \tag{CM1}
\]
For distinct roots \(x_0,y_0\), let P,Q be the two nonempty edge arcs joining them. For an induced sector define
\[
 k_{x_0y_0}(D)=\mathbf1_{\{x_0,y_0\in D\}}
       \langle s_{x_0}s_{y_0}\rangle^{\mathrm f}_{G[D],\,2J,\,0},
 \qquad K_{x_0y_0}(\eta)=k_{x_0y_0}(D)+k_{x_0y_0}(V\setminus D).
 \tag{CM2}
\]
A missing root or distinct native components gives correlation zero. On the diagonal define \(K_{xx}=1\).

Conditioning the actual pair on \(\eta\) substitutes \(\sigma'_x=\eta_x\sigma_x\) in its energy:
\[
 \sum_{e=xy}J_e\sigma_x\sigma_y(1+\eta_x\eta_y).
\]
Edges joining opposite sectors vanish; retained edges have exactly twice their original strength. The two finite induced sectors are independent free zero-field systems. Independent sector flips give zero for roots in opposite sectors, and hence
\[
 E_{\mathbb P}(\sigma_{x_0}\sigma_{y_0}\mid\eta)=K_{x_0y_0}.
 \tag{CM3}
\]
This finite identification makes no assertion about uniqueness at doubled temperature on an infinite graph.

Put
\[
 u_e=\tanh J_e,\qquad t_e=\tanh(2J_e)=\phi(u_e),
 \quad \phi(u)=\frac{2u}{1+u^2},\qquad
 u_F=\prod_{e\in F}u_e,\quad t_F=\prod_{e\in F}t_e,
\]
\[
 p=u_P,\quad q=u_Q,\quad a_*=t_P,\quad b_*=t_Q,\quad
 D_0=(1+pq)^2,\quad g=\frac{p+q}{1+pq}.
 \tag{CM4}
\]
Empty products equal one. The parameter g is the original root correlation, so \(E_{\mathbb P}K=g\) by CM3.

The original bond signs \(\tau_e=\sigma_x\sigma_y\) are independent signs with means \(u_e\), conditioned on \(\tau_E=1\). The root spin is independently fair: the spin-to-bond map is two-to-one onto these parity-constrained bond configurations. Each original parity event has probability \((1+pq)/2\). In particular the conditioned mean of \(\tau_P\) is \(E[\tau_P(1+\tau_E)]/(1+pq)=(p+q)/(1+pq)\), verifying the stated g directly.

For any even vertex sets A,B choose edge representatives T,U with \(\partial T=A,\ \partial U=B\). There are two choices of each, related by full-cycle complementation. Then
\[
 Y=\sigma_A\sigma'_B=\tau_T\tau'_U,\qquad R=T\triangle U.
\]
Empty or overlapping A,B are allowed. Repeated spin labels are reduced by \(\sigma_x^2=1\) before forming their parity sets. For \(F=P,Q\) write
\[
 x_F=u_{T\cap F},\quad \bar x_F=u_{F\setminus T},\quad
 y_F=u_{U\cap F},\quad \bar y_F=u_{F\setminus U},
\]
\[
 \alpha_F=x_Fy_F+\bar x_F\bar y_F,\quad
 \beta_F=x_F\bar y_F+\bar x_Fy_F,\quad
 c_F=\prod_{e\in F}\frac{1+u_e^2}{2}.
 \tag{CM5}
\]
In particular \(c_Pa_*=p,\ c_Qb_*=q\).

Let \(I_F\) indicate equal overlap spins along every edge of F. Before imposing the two original parity constraints, a single constrained edge contributes
\[
 E[\mathbf1_{\{\tau=\tau'\}}\tau^a(\tau')^b]
 =\begin{cases}(1+u^2)/2,&a+b\ \hbox{even},\\u,&a+b\ \hbox{odd}.\end{cases}
\]
Both parity indicators supply a factor \(1/4\), canceled by the same factor in the product of the two parity probabilities. Thus the retained normalizer is exactly \(D_0=(1+pq)^2\). Equal choices of parity flips retain the xor exponents; unequal choices complement them. Multiplying the four resulting products gives
\[
 \begin{aligned}
 D_0E(I_PY)&=c_P\{t_{R\cap P}\alpha_Q+t_{P\setminus R}\beta_Q\},\\
 D_0E(I_QY)&=c_Q\{t_{R\cap Q}\alpha_P+t_{Q\setminus R}\beta_P\},\\
 D_0E(I_EY)&=2c_Pc_Q(t_R+t_{E\setminus R}).
 \end{aligned}
 \tag{CM6}
\]
The last factor two retains the two equal and the two unequal parity choices.

A proper native component of a cycle is a path, whose free bond signs are independent with their native edge means. If only P connects the roots, its native correlation is \(a_*\); if only Q does, it is \(b_*\). If both do, the same single-parity computation on the full native cycle gives \((a_*+b_*)/(1+a_*b_*)\). Therefore
\[
 K=a_*I_P+b_*I_Q
       -\frac{a_*b_*(a_*+b_*)}{1+a_*b_*}I_E.
 \tag{CM7}
\]
This keeps the negative whole-cycle correction. Define
\[
 r=t_{R\cap P},\quad s=t_{P\setminus R},\quad
 v=t_{R\cap Q},\quad w=t_{Q\setminus R},\quad
 N=(x_Px_Q+\bar x_P\bar x_Q)(y_Py_Q+\bar y_P\bar y_Q).
\]
Then \(a_*=rs,\ b_*=vw,\ EY=N/D_0\). Substituting CM6–7 and subtracting \(EK\,EY=gN/D_0\) gives the exact GC7 residual, rederived here:
\[
 \begin{split}
 \mathcal F(r,s,v,w)
 &:=
 D_0\operatorname{Cov}_{\mathbb P}(K,Y)\\
 &=p(r\alpha_Q+s\beta_Q)+q(v\alpha_P+w\beta_P)
           -2pqH(r,s,v,w)-gN,\\
 H(r,s,v,w)&=\frac{(rs+vw)(rv+sw)}{1+rsvw}.
 \end{split}
 \tag{CM8}
\]
The first equality applies to actual native coordinates. With the original products held fixed, the second line also defines an algebraic function at other coordinates. It does not assign a probability law to those relaxed coordinates.

## 2. Eight original products, a weaker box and its symmetries

For \(F=P,Q\) group edges according to their two T,U membership bits:
\[
 z_{F,ab}=\prod_{\substack{e\in F\\(\mathbf1_T(e),\mathbf1_U(e))=(a,b)}}u_e,
 \qquad (a,b)\in\{0,1\}^2.
\]
They determine all original factors, for example
\[
 x_F=z_{F,10}z_{F,11},\quad\bar x_F=z_{F,00}z_{F,01},
 \quad y_F=z_{F,01}z_{F,11},\quad\bar y_F=z_{F,00}z_{F,10}.
\]
Set
\[
 j=z_{P,00}z_{P,11},\quad k=z_{P,01}z_{P,10},\quad
 l=z_{Q,00}z_{Q,11},\quad m=z_{Q,01}z_{Q,10}.
 \tag{CM9}
\]
Thus \(p=jk,\ q=lm\). These j,k,l,m are product parameters, not root labels.

First suppose all eight products are positive, and let \(L_{F,ab}=-\log z_{F,ab}\). Define
\[
 x=L_{P,00}-L_{P,11},\quad y=L_{P,01}-L_{P,10},\quad
 x'=L_{Q,00}-L_{Q,11},\quad y'=L_{Q,01}-L_{Q,10},
\]
\[
 a=|x|,\quad b=|y|,\quad c=|x'|,\quad d=|y'|.
 \tag{CM10}
\]
All L's are nonnegative, so
\[
 0<j\le e^{-a},\quad 0<k\le e^{-b},\quad
 0<l\le e^{-c},\quad 0<m\le e^{-d}.
 \tag{CM11}
\]
Direct multiplication gives
\[
 \alpha_P=2p\cosh x,\quad\beta_P=2p\cosh y,\quad
 \alpha_Q=2q\cosh x',\quad\beta_Q=2q\cosh y',
\]
\[
 N=2pq\{\cosh(x+x')+\cosh(y+y')\}.
 \tag{CM12}
\]
For the last identity the two factors of N are
\(2\sqrt{pq}\cosh[(x+x'+y+y')/2]\) and
\(2\sqrt{pq}\cosh[(x+x'-y-y')/2]\).

Dividing CM8 by \(2pq>0\) and increasing the arguments of its subtracted coshes to sums of absolute values gives
\[
 \frac{\mathcal F(r,s,v,w)}{2pq}\ge
 \Psi(r,s,v,w):=
 v\cosh a+w\cosh b+r\cosh c+s\cosh d-H(r,s,v,w)-gS,
\]
\[
 S=\cosh(a+c)+\cosh(b+d),\qquad g=\frac{jk+lm}{1+jklm}.
 \tag{CM13}
\]
We shall prove \(\Psi\ge0\) on the entire weak box
\[
 \mathcal B=[k,1]\times[j,1]\times[m,1]\times[l,1].
 \tag{CM14}
\]
Actual native coordinates belong to this box because \(\phi(u_e)\ge u_e\) for every edge. All later changes of j,k,l,m used to enlarge a subtracted g are algebraic inequalities for CM13; they do not replace the original pair measure in CM8.

Two genuine cycle relabelings will supply the symmetric cases. Exchanging P,Q sends
\[
 (r,s,v,w;j,k,l,m;a,b,c,d)
 \longmapsto(v,w,r,s;l,m,j,k;c,d,a,b).
\]
Complementing U on the full cycle changes no represented character and sends
\[
 (r,s,v,w;j,k,l,m;a,b,c,d)
 \longmapsto(s,r,w,v;k,j,m,l;b,a,d,c).
 \tag{CM15}
\]
Both preserve \(\mathcal F,H,\Psi\), transport the thresholds and act transitively on the four coordinates. For H the direct derivative is
\[
 \partial_r^2H=
 \frac{2sv(1-s^2w^2)(1-v^2w^2)}{(1+rsvw)^3}\ge0.
 \tag{CM16}
\]
The other three second derivatives follow by CM15. Hence \(\Psi\) is concave in each native coordinate separately. Successive one-variable concavity reduces its sign on \(\mathcal B\) to the sixteen corners. Degenerate intervals require no division by interval length.

The next three sections pay all six two-coordinate faces with the remaining two coordinates equal to one; they include all corners with at most two weak coordinates. Sections 6 and 7 pay the all-weak and the four three-weak corners respectively. No joint concavity or unexplained monotonicity of native coordinates is used.

## 3. The same-arc face: \(v=w=1\)

Here \(H=r+s\). Decreasing r,s to k,j lowers \(\Psi\), since their remaining coefficients are \(\cosh c-1,\cosh d-1\). Also \(q=lm\le e^{-c-d}\), and g is nondecreasing in each original arc product because
\(\partial_pg=(1-q^2)/(1+pq)^2\ge0\). It suffices to prove
\[
 G=\cosh a+\cosh b+k(\cosh c-1)+j(\cosh d-1)
       -\frac{jk+e^{-c-d}}{1+jke^{-c-d}}
             \{\cosh(a+c)+\cosh(b+d)\}\ge0
 \tag{CM17}
\]
for \(0<j\le e^{-a},\ 0<k\le e^{-b}\).

### 3.1 Positive removal of a log difference

Put \(h=e^{-a}\), \(\alpha=j/h\le1\), \(\kappa=\alpha k\), \(z=e^{-c}\), \(t=e^{-d}\), \(q_0=zt\) and \(\ell=e^{-b}\ge k\). Set h to one while keeping \(\alpha,k,b,c,d\) fixed, so j becomes \(\alpha\); call the new value \(G_0\). The exact expansion is
\[
 (1+\kappa hq_0)G
 =h(1+\kappa q_0)G_0+
     A_0(h^{-1}-h)+B_0(1-h)+E_1h(1-h),
 \tag{CM18}
\]
\[
 A_0=\frac{1-t}{2},\quad
 E_1=\frac{\kappa z(1-t)}2\{1-\alpha(1-t)\}\ge0,
\]
\[
 B_0=(1-z)(\cosh b-\kappa)
       +(k-\kappa)(\cosh c-1)
       +\frac{z(1-t)}2\{\ell(1+t)-\kappa\}\ge0.
 \tag{CM19}
\]
All signs use \(0<\alpha\le1,\ \kappa\le k\le\ell\le1\).

To verify every coefficient, let \(V=\cosh b+k(\cosh c-1)\) and \(E_0=\cosh(b+d)\). Before comparison with h=1 the left side of CM18 equals
\[
 \begin{split}
 \frac{A_0}{h}
 &+\left\{V-q_0E_0-\frac{\kappa(e^c-q_0)}2\right\}\\
 &+h\left\{\frac{1-q_0e^{-c}}2+\alpha(\cosh d-1)
                         +\kappa(q_0V-E_0)\right\}
       -E_1h^2.
 \end{split}
 \tag{CM20}
\]
The constant in braces is CM19's \(B_0\). The quadratic coefficient uses
\(\alpha t(\cosh d-1)=\alpha(1-t)^2/2\). Subtracting h times the value at one proves CM18 without requiring any sign for the remaining linear coefficient.

Thus \(G_0\ge0\) implies \(G\ge0\). Formula CM17 is invariant under
\((a,b,c,d,j,k)\mapsto(b,a,d,c,k,j)\).
Apply the same reduction to b after a is zero. It remains to prove
\[
 G_{00}=2+k_0(\cosh c-1)+j_0(\cosh d-1)
           -\gamma(\cosh c+\cosh d)\ge0,\qquad
 \gamma=\frac{j_0k_0+e^{-c-d}}{1+j_0k_0e^{-c-d}},
 \tag{CM21}
\]
with \(j_0,k_0\in(0,1]\).

### 3.2 The remaining fixed-sum inequality

Fix \(L=c+d\), so \(\gamma\) is fixed. Then
\[
 G_{00}=2-j_0-k_0+(k_0-\gamma)\cosh c
                         +(j_0-\gamma)\cosh(L-c).
 \tag{CM22}
\]
If both cosh coefficients are nonnegative, all three terms displayed are nonnegative. Otherwise the minimum over \(0\le c\le L\) is at an endpoint: two nonpositive coefficients give concavity; opposite signs give a derivative of one sign,
\((k_0-\gamma)\sinh c-(j_0-\gamma)\sinh(L-c)\).
Zero coefficients and \(L=0\) are included.

At c=0 put \(q_1=e^{-L}\). Increasing \(j_0k_0\) to \(j_0\) in the subtracted \(\gamma\) gives the lower bound
\[
 \begin{split}
 &2+j_0(\cosh L-1)
       -\frac{j_0+q_1}{1+j_0q_1}(1+\cosh L)\\
 &\hspace{1cm}=
 \frac{(1-j_0)(1-q_1)\{3-j_0+(1+j_0)q_1\}}
       {2(1+j_0q_1)}\ge0.
 \end{split}
 \tag{CM23}
\]
The other endpoint is identical with \(j_0\) replaced by \(k_0\). This proves the whole same-arc face. Arc exchange supplies the face \(r=s=1\).

## 4. The same-type face: \(s=w=1\)

Here \(H=r+v\). Decrease r,v to k,m, then increase p,q to \(ke^{-a},me^{-c}\). Let \(h=e^{-a},z=e^{-c},E_0=\cosh(b+d)\), and
\[
 T=\cosh b+\cosh d-m-k\ge0.
\]
The lower expression is
\[
 F=T+m\cosh a+k\cosh c
       -\frac{kh+mz}{1+kmhz}\{\cosh(a+c)+E_0\}.
 \tag{CM24}
\]
Its positive-denominator numerator is the polynomial
\[
 \begin{split}
 P(h,z):=2(1+kmhz)F
 ={}&2T+h\{m(1+k^2)-2kE_0\}
       +z\{k(1+m^2)-2mE_0\}+2Tkmhz\\
 &-k(1-m^2)h^2z-m(1-k^2)hz^2.
 \end{split}
 \tag{CM25}
\]
It is separately concave on \([0,1]^2\). Set \(\ell=e^{-b},t=e^{-d}\); then \(k\le\ell,\ m\le t\). At (0,0), \(P=2T\ge0\). At (1,1),
\[
 P=2(1+km)\left[
 \cosh b+\cosh d-\frac{k+m}{1+km}(1+E_0)\right]\ge0,
 \tag{CM26}
\]
because \((k+m)/(1+km)\le(\ell+t)/(1+\ell t)\) and
\[
 \frac{\ell+t}{1+\ell t}\{1+\cosh(b+d)\}=\cosh b+\cosh d.
\]
At (1,0),
\[
 P=2(\cosh b+\cosh d-k-kE_0)-m(1-k^2).
 \tag{CM27}
\]
This is nonincreasing in m,k: its derivatives are \(-(1-k^2)\) and \(-2(1+E_0)+2mk<0\). Thus its minimum at \(m=t,k=\ell\) equals
\[
 2(1+E_0)\frac{t(1-\ell^2)}{1+\ell t}
       -t(1-\ell^2)=\frac{1-\ell^2}{\ell}\ge0.
 \tag{CM28}
\]
The (0,1) corner gives the symmetric nonnegative value \((1-t^2)/t\). Successive concavity proves CM25's sign and hence the whole same-type face. Complementing U supplies the face \(r=v=1\).

## 5. The crossed face: \(s=v=1\)

Here \(H=(r+w)^2/(1+rw)\). First take \(r=k,w=l\) and increase p,q to \(ke^{-a},le^{-d}\). With
\[
 h=e^{-a},\quad t=e^{-d},\quad
 \gamma=\frac{kh+lt}{1+klht},\quad H_0=\frac{(k+l)^2}{1+kl},
\]
the lower expression is
\[
 F=\cosh a+\cosh d+k\cosh c+l\cosh b
          -H_0-\gamma\{\cosh(a+c)+\cosh(b+d)\}.
 \tag{CM29}
\]
Since \(\gamma\ge le^{-d}\), the b-dependent term \(l\cosh b-\gamma\cosh(b+d)\) is nonincreasing:
\[
 (l-\gamma\cosh d)\sinh b-\gamma\sinh d\cosh b
       \le-\gamma\sinh d\,e^{-b}\le0.
\]
The c-dependent term is similarly nonincreasing because \(\gamma\ge ke^{-a}\). Therefore increase b,c to their allowed upper values
\(b_*=-\log k,\ c_*=-\log l\).
At those values there is an exact cancellation:
\[
 \gamma\{\cosh(a+c_*)+\cosh(b_*+d)\}
      =\frac{h/t+t/h+k/l+l/k}{2},\qquad
 k\cosh c_*+l\cosh b_*=kl+\frac{k/l+l/k}{2}.
 \tag{CM30}
\]
It uses \((hl)(kt)=klht\). The resulting expression is
\[
 F_*=\frac{(1-k^2)(1-l^2)}{1+kl}
       +\frac{(1-h)(1-t)(h+t)}{2ht}\ge0,
 \tag{CM31}
\]
where \(1+kl-H_0=(1-k^2)(1-l^2)/(1+kl)\).

The other three corners of the r,w rectangle already belong to the same-arc faces from Section 3. Separate concavity, either CM16 or directly
\(\partial_r^2H=2(1-w^2)^2/(1+rw)^3\), proves its whole sign. Complementing U supplies the other crossed face \(r=w=1\). The three displayed face types and CM15 thus cover all six choices of two variable native coordinates, and all their upper subfaces.

## 6. The all-weak corner

At \((r,s,v,w)=(k,j,m,l)\),
\[
 H=g(km+jl),\qquad
 \Psi=f(a,c)+\widetilde f(b,d)-g(km+jl),
\]
\[
 f(a,c)=m\cosh a+k\cosh c-g\cosh(a+c),\quad
 \widetilde f(b,d)=l\cosh b+j\cosh d-g\cosh(b+d).
 \tag{CM32}
\]
In this section keep the positive j,k,l,m fixed and write
\[
 A_*=-\log j,\quad B_*=-\log k,\quad
 C_*=-\log l,\quad D_*=-\log m.
\]
The allowed rectangles are \((a,c)\in[0,A_*]\times[0,C_*]\) and \((b,d)\in[0,B_*]\times[0,D_*]\). Notice \(g\ge jk\) and \(g\ge lm\).

### 6.1 A pair-minimum lemma

The minimum of f is attained at \((0,0)\) or \((A_*,C_*)\). Indeed, a positive interior critical point satisfies
\[
 m\sinh a=k\sinh c=g\sinh(a+c).
\]
At such a point,
\[
 f_{aa}=g\frac{\sinh c}{\sinh a},\quad
 f_{cc}=g\frac{\sinh a}{\sinh c},\quad
 f_{ac}=-g\cosh(a+c),\quad
 \det\nabla^2f=-g^2\sinh^2(a+c)<0.
 \tag{CM33}
\]
It cannot be a local minimum. On the upper edge \(a=A_*\), use
\(g\ge jk=ke^{-A_*}\), equivalently \(k\le ge^{A_*}\), to get
\[
 \partial_cf=(k-g\cosh A_*)\sinh c-g\sinh A_*\cosh c
          \le-g\sinh A_*e^{-c}\le0.
 \tag{CM34}
\]
On \(c=C_*\), the analogous derivative is nonpositive because \(g\ge lm=me^{-C_*}\). On either lower edge the expression is a constant plus a fixed multiple of a single cosh, so its minimum is at an endpoint. The two mixed corners are dominated by \((A_*,C_*)\) on the upper edges. Compactness gives the assertion. If either upper bound is zero, the corresponding one-dimensional lower-edge statement directly proves it.

For \(\widetilde f\) the same argument uses \(g\ge jk=je^{-B_*}\) and \(g\ge lm=le^{-D_*}\). Thus its minimum is attained at \((0,0)\) or \((B_*,D_*)\). Put
\[
 \begin{aligned}
 X_0&=m+k-g,&
 X_1&=m\cosh A_*+k\cosh C_*-g\cosh(A_*+C_*),\\
 Y_0&=l+j-g,&
 Y_1&=l\cosh B_*+j\cosh D_*-g\cosh(B_*+D_*).
 \end{aligned}
\]
It suffices to prove the four quantities
\[
 F_{\mu\nu}=X_\mu+Y_\nu-g(km+jl)\ge0,\qquad
 \mu,\nu\in\{0,1\}.
 \tag{CM35}
\]

### 6.2 Both pairs at their upper ends

Expanding the four coshes gives \(X_1+Y_1=jm+kl\). More explicitly,
\[
 g\{\cosh(A_*+C_*)+\cosh(B_*+D_*)\}
   =\frac{m/j+k/l+l/k+j/m}{2},
\]
which cancels the reciprocal terms from the positive coshes. Hence
\[
 F_{11}=
 \frac{jm(1-k^2)(1-l^2)+kl(1-j^2)(1-m^2)}
      {1+jklm}\ge0.
 \tag{CM36}
\]

### 6.3 Both pairs at zero

The positive-denominator numerator is
\[
 N_{00}:=(1+jklm)F_{00}
 =(j+k+l+m)(1+jklm)-(jk+lm)(2+km+jl).
 \tag{CM37}
\]
It is separately concave in each of j,k,l,m:
\[
 \partial_j^2N_{00}=-2kl(1-m),\quad
 \partial_k^2N_{00}=-2jm(1-l),\quad
 \partial_l^2N_{00}=-2jm(1-k),\quad
 \partial_m^2N_{00}=-2kl(1-j).
 \tag{CM38}
\]
Its minimum on \([0,1]^4\) is therefore at a vertex. Two exhaustive algebraic classes suffice there. If \(jk=1\) or \(lm=1\), the numerator is zero. Otherwise both products are zero and the numerator is \(j+k+l+m\ge0\). This proves \(F_{00}\ge0\). These polynomial vertex evaluations do not claim a physical native law at an infinite logarithm.

### 6.4 The two mixed pair choices

With k,m fixed and positive, \(B_*,D_*\) are fixed. The first mixed numerator is
\[
 \begin{split}
 N_{01}:=(1+jklm)F_{01}
 ={}&(1+jklm)\{m+k+l\cosh B_*+j\cosh D_*\}\\
 &-(jk+lm)\{1+\cosh(B_*+D_*)+km+jl\}.
 \end{split}
 \tag{CM39}
\]
Its coefficients of \(j^2,l^2\) are respectively
\(-kl(1-m^2)/2\) and \(-jm(1-k^2)/2\), so it is separately concave in j,l. Its four endpoint values are
\[
 \begin{array}{c|cccc}
 (j,l)&(0,0)&(1,0)&(0,1)&(1,1)\\ \hline
 N_{01}&m+k&\frac32m(1-k^2)&\frac32k(1-m^2)&0 .
 \end{array}
 \tag{CM40}
\]
For instance
\(\cosh D_*-k\cosh(B_*+D_*)=m(1-k^2)/2\)
pays the reciprocal cancellation at (1,0), with the other terms contributing \(m(1-k^2)\). At (1,1), use
\[
 \cosh B_*+\cosh D_*=
       \frac{k+m}{1+km}\{1+\cosh(B_*+D_*)\},
 \qquad \frac{k+m}{1+km}(1+km)=k+m .
\]
This verifies zero directly.

For \(N_{10}:=(1+jklm)F_{10}\), hold j,l positive and fixed instead. The coefficients of \(k^2,m^2\) are
\(-jm(1-l^2)/2\) and \(-kl(1-j^2)/2\). Its four values at
\((k,m)=(0,0),(1,0),(0,1),(1,1)\) are
\[
 j+l,\qquad \frac32l(1-j^2),\qquad
 \frac32j(1-l^2),\qquad0.
 \tag{CM41}
\]
These follow either by the same expansion or by exchanging \((j,l)\) with \((k,m)\) in the preceding pair argument. Successive concavity proves both mixed signs. Equations CM33–41 therefore establish
\[
 \Psi(k,j,m,l)\ge0
 \tag{CM42}
\]
for every permitted set of log differences.

## 7. The four corners with exactly three weak coordinates

Consider \((r,s,v,w)=(k,j,m,1)\). The original parameter l now appears in \(\Psi\) only through \(q=lm\), with \(l\le e^{-c}\). Increasing l there to \(z=e^{-c}\) increases the subtracted g and can only lower \(\Psi\). Set
\[
 H_0=\frac{(kj+m)(km+j)}{1+jkm},\quad E_0=\cosh(b+d),\quad
 T=m\cosh a+\cosh b+j\cosh d-H_0.
\]
The resulting lower expression is
\[
 F=T+k\cosh c-\frac{jk+mz}{1+jkmz}
                    \{\cosh(a+c)+E_0\}.
 \tag{CM43}
\]
Clearing its positive denominator, using
\(\cosh c=(z+z^{-1})/2\) and
\(\cosh(a+c)=(e^az^{-1}+e^{-a}z)/2\), gives
\[
 (1+jkmz)F=A_0/z+B_0+C_0z-E_1z^2,
 \tag{CM44}
\]
\[
 A_0=\frac{k(1-je^a)}2\ge0,\quad
 E_1=\frac{m(e^{-a}-jk^2)}2\ge0,\quad
 C_0=\frac{k(1-je^{-a})}2+jkmT-mE_0,
\]
\[
 B_0=\frac{me^{-a}+jk^2m}{2}+\cosh b+j\cosh d-H_0
                                  -jk\cosh(b+d).
 \tag{CM45}
\]
No sign is required for \(C_0\). In particular the negative mixed term in \(B_0\) is retained.

The elementary identity
\[
 k+jm-H_0=\frac{k(1-j^2)(1-m^2)}{1+jkm}\ge0
\]
and \(B_*=-\log k\) give the following full decomposition:
\[
 \begin{split}
 B_0={}&\frac m2(e^{-a}-j)+(\cosh b-k)
       +jk\{\cosh(B_*+d)-\cosh(b+d)\}\\
 &+\frac{j(1-k^2)}2(e^{-d}-m)
       +\frac{k(1-j^2)(1-m^2)}{1+jkm}\ge0 .
 \end{split}
 \tag{CM46}
\]
To check it, substitute
\(\cosh d-k\cosh(B_*+d)=(1-k^2)e^{-d}/2\).
Every displayed summand is nonnegative by CM11 and \(b\le B_*\).

Let \(F_0\) be CM43's value at z=1, with j,k,m,a,b,d fixed. Subtracting z times CM44 at one yields
\[
 (1+jkmz)F=
 z(1+jkm)F_0+A_0(z^{-1}-z)+B_0(1-z)+E_1z(1-z)\ge0.
 \tag{CM47}
\]
The final inequality follows because all added terms are nonnegative, and \(F_0\ge0\): at z=1 the compressed scalar data have \(l=1,c=0\), so the native point \((k,j,m,1)\) is their all-weak corner, already paid by CM42. This is an application of the scalar result at new allowed data, not an assertion that the original probability law changed. Thus the original-data three-weak corner is nonnegative. The transitive relabelings CM15 pay the other three.

## 8. The entire weak box, zero products and actual finite cycles

Sections 3–5 cover all corners with at most two weak coordinates. Section 6 covers the all-weak corner; Section 7 covers the four remaining corners. Applying the separate concavity of CM16 successively in all four native coordinates therefore gives
\[
 \Psi(r,s,v,w)\ge0
 \quad\text{for all }(r,s,v,w)\in\mathcal B
 \quad\text{and all positive original type products}.
 \tag{CM48}
\]
Repeated endpoints and equalities in any preceding bound are allowed. The proof uses no strict positive margin.

Multiply back by \(2pq>0\) in CM13. The original rational function \(\mathcal F_{\boldsymbol z}\) is continuous in the eight products and four native coordinates on the whole closed cube; its denominators \(1+pq\) and \(1+rsvw\) are positive. For a boundary eight-tuple and any chosen point of its weak box, take positive eight-tuples converging to it, and replace every native coordinate by the maximum of its fixed target value and its approximating original-product threshold. The new coordinates belong to their boxes and converge to the target. Passing to the limit in \(\mathcal F\) proves
\[
 \boxed{\quad \mathcal F_{\boldsymbol z}(r,s,v,w)\ge0
       \quad\text{on every closed original-product weak box.}\quad}
 \tag{CM49}
\]
This order never divides by \(pq=0\) or retains a divergent log expression. Empty types equal one and are included.

The tight lower coordinates from GC's eight-type reduction are
\[
 \ell_r=\phi(z_{P,01})\phi(z_{P,10}),\quad
 \ell_s=\phi(z_{P,00})\phi(z_{P,11}),\quad
 \ell_v=\phi(z_{Q,01})\phi(z_{Q,10}),\quad
 \ell_w=\phi(z_{Q,00})\phi(z_{Q,11}).
\]
Each is at least its corresponding weak threshold because \(\phi(z)\ge z\). Therefore CM49 proves all sixteen tight endpoint functions nonnegative, and indeed proves more than those endpoint signs. No necessity construction or finite realization at a zero-product upper-native corner is needed for this implication.

Actual native products are in the weak box edge by edge. Returning to their exact CM8 identity and \(D_0=(1+pq)^2>0\) proves:

**Theorem CM-Cycle.** On every finite free zero-field ferromagnetic simple cycle with arbitrary finite strengths \(J_e\ge0\), every two distinct roots and every even vertex subsets A,B satisfy
\[
 \boxed{\ \operatorname{Cov}_{\mu\otimes\mu}
       (K_{x_0y_0},\sigma_A\sigma'_B)\ge0.\ }
 \tag{CM50}
\]
The diagonal extension is zero covariance because \(K_{xx}=1\). Actual zero strengths can alternatively be obtained by finite-spin continuity from positive finite strengths. No comparison with independently chosen native strengths is asserted.

## 9. Nonnegative sources and the finite physical-exterior corollary

Let \(f_x\ge0\) on V and define the actual finite native-domain variance
\[
 F_f(D)=
 \operatorname{Var}^{\mathrm f}_{G[D],\,2J,\,0}
              \left(\sum_{x\in D}f_xs_x\right)
       =\sum_{x,y\in V}f_xf_yk_{xy}(D).
\]
The variance is centered automatically by zero field. Under a global flip of the second original replica, the pair law is unchanged, D is exchanged with its complement, and every even-even Y is unchanged. Consequently
\[
 \operatorname{Cov}_{\mathbb P}(F_f(D),Y)
 =\frac12\sum_{x,y\in V}f_xf_y
             \operatorname{Cov}_{\mathbb P}(K_{xy},Y)\ge0,
 \qquad
 E_{\mathbb P}F_f(D)
 =\frac12\operatorname{Var}_{\mu}\left(\sum_xf_x\sigma_x\right).
 \tag{CM51}
\]
This pays all diagonal terms, empty A,B and coincident marks as well as the off-diagonal terms. It uses nonnegative source weights; no claim for arbitrary signed weights is made.

Now let H be any finite zero-field ferromagnetic graph containing V such that **\(H[V]=G\)** and the original internal strengths on G are exactly the same J. External edges and exterior vertices may have arbitrary finite nonnegative strengths. Let \(\mu_H\) be its free original Ising law, and form D on V from two independent \(\mu_H\) replicas. The functional \(F_f(D)\) still uses the induced part of the fixed cycle G, at its same strengths doubled, with free boundary. It does not include exterior native paths.

Integrating exterior spins gives the original marginal density
\[
 \frac{d(\mu_H|_V)}{d\mu}(\sigma)
       =\frac{M(\sigma)}{E_\mu M},\qquad
 M(\sigma)=\sum_{\substack{A\subseteq V\\|A|\ {\rm even}}}
                           c_A\sigma_A,\qquad c_A\ge0 .
 \tag{CM52}
\]
Here is the required finite positivity proof. Expand each exterior-edge factor as
\(\cosh J_e(1+\tanh J_e\,\sigma_x\sigma_y)\) and sum all spins outside V. A term survives exactly when every exterior vertex has even incident selected-edge degree. Its remaining boundary set in V has even cardinality by the parity of the total degree. The coefficient is a nonnegative product of the original \(\tanh J_e\)'s times positive cosh and spin-sum factors. The empty selection gives a positive constant coefficient, and the unexpanded conditional partition sum M is everywhere strictly positive. This pays the full multiplier, including all even boundary sets, without a ferromagnetic inequality for a signed Fourier test.

The actual pair marginal has density
\[
 \frac{M(\sigma)M(\sigma')}{(E_\mu M)^2}
\]
with respect to the same original \(\mathbb P=\mu\otimes\mu\). Subtracting the original source expectation from the modified one with this exact squared denominator gives
\[
 \begin{split}
 E_{\mu_H\otimes\mu_H}F_f(D)-E_{\mathbb P}F_f(D)
 =\frac{\displaystyle\sum_{A,B\ {\rm even}}c_Ac_B\,
          \operatorname{Cov}_{\mathbb P}
                 (F_f(D),\sigma_A\sigma'_B)}
        {(E_\mu M)^2}\ge0 .
 \end{split}
 \tag{CM53}
\]
Indeed \(E_{\mathbb P}[M(\sigma)M(\sigma')]=(E_\mu M)^2\). All coefficients of the complete finite sum are paid by CM51; no terms are omitted based on a subset of test roles.

**Corollary CM-Exterior.** With all the preceding finite hypotheses,
\[
 \boxed{\quad
 E_{\mu_H\otimes\mu_H}F_f(D)\ge
       \frac12\operatorname{Var}^{\mathrm f}_{G,J,0}
                         \left(\sum_{x\in V}f_x\sigma_x\right).
 \quad}
 \tag{CM54}
\]
If a sequence of such original free extensions has a locally convergent spin law, this same fixed-cycle inequality passes to that limit: the finitely supported pair function \(F_f(D)\) depends on only finitely many binary spins. This is a statement about a fixed finite native functional, with no infinite-volume free-\(2J\) state identification or uniqueness assumption.

The comparator in CM54 is the original free cycle. The proof does not order two arbitrary intermediate exterior laws. A selected induced graph with overlapping cycles is not a cycle; replacing it by one while retaining its full native functional is not justified by this corollary. No cactus/articulation theorem or stronger critical cubic conclusion is adopted in this manuscript.

## 10. Sources, formation, attribution and scope

The exact finite residual and separate native-coordinate concavity were established in the upstream GC development by **/root/peer_survey_recent** and **/root**. Its complete 504-LF main is used at SHA256 **dfa5eb57dec7aeec49fe36c55574faa1cb4eb5d10e4806e281af46421a71d0fa**. CM1–16 rederive the actual two-replica law, both parity normalizers, the whole-cycle correction and the eight-type formulas explicitly. The full same-byte source was personally read before this work and freshly reread completely during manuscript formation. Its then-unresolved fifteen-endpoint statements remain unchanged in that historical source.

Root's 110-LF all-upper development at SHA256 **7003e459a771d49989d3122e493e3bea61de2d14fd1ace51d928b1e6716b9c87** was personally read completely, and freshly reread in this formation. It is the credited predecessor all-upper proof. The author's CE main at SHA256 **37e6ce94ef57760ac4da2549239597acdc9035c29a4f9dcbd20d8cec883375c2** proves the four original-product threshold lines and four single-lower endpoints. Its complete 191-LF body was personally read and rechecked before its freeze; that exact reading is carried here after byte verification. The present same-arc argument extends CE's positive exponential decomposition. Sections 3–5 also pay their own upper subfaces, so no omitted positive margin or CE endpoint sign is used to fill a gap in the new full-box proof.

The CE independent report and receipt were completely read for a separate author reception immediately before this manuscript was assembled; that acceptance is a separate new record. Their exact identities and actual reading scope are retained as nonpremise formation context. Upstream GC review and acceptance files are not mathematical premises here, and no fresh complete reading of those reports is claimed. No source author's or reviewer's deeper source reading is borrowed as the present author's own. The accompanying ledger and manifest distinguish complete source bodies, identity-only records and this work's independently derived finite arguments.

The unchanged first CM checkpoint proves the three types of two-coordinate faces and leaves the other five weak corners open there. The separately saved all-weak/three-weak checkpoint adds the pair-minimum lemma, four pair choices and the three-weak reduction. Neither checkpoint receives a retrospective independent verdict. Their exact identities are bound in the formation metadata.

Root proposed the original-product weak box, continued endpoint development and the assembly of all newly paid cases. The present author derived the three face proofs, the pair upper-edge reduction and four combinations, and the three-weak positive decomposition. Root independently developed the paired-function viewpoint and interior Hessian obstruction during this development and is a mathematical collaborator. Root's subsequent checks are author checks, not a nonauthor review.

Before either the all-weak checkpoint or this manuscript was written, the author sent root a preliminary three-weak Laurent constant with its term \(-jk\cosh(b+d)\) accidentally omitted. Direct re-expansion found the omission; root was notified promptly. The correct CM45 retains it, and CM46 is the positive decomposition paying the true coefficient. No saved or frozen mathematical manuscript contained the erroneous expression. This disclosed author-development correction is not an independent reviewer proof repair.

All mathematics here is finite and analytic: spin duplication, parity projection, hyperbolic identities, one-variable concavity, the two-variable critical-point test and a finite exterior high-temperature expansion. No GKS, current-switching, FK association, infinite conditional-state theorem or external critical exponent is required for these new claims. No new primary-paper theorem or exhaustive priority search is claimed. The proof is not a mathematical program, finite-spin enumeration, symbolic-program result or numerical parameter test.

Only new files in cycle-multiple-lower-investigation/ were created for this manuscript. Python was used solely through uv run --no-project for exact copies, text counts, bytes, identities and JSON metadata. No mathematical program, parameter scan, simulation, fit, old checker or Actions job was run; AGENTS2 was not read. All older frozen proofs, source originals, review records, repository, Forum and other units remain unchanged.

The full finite-cycle coefficient property and its stated finite physical-exterior baseline are the claimed increment. The original critical three-dimensional non-Gaussian conformal scaling-limit problem remains **OPEN**.
