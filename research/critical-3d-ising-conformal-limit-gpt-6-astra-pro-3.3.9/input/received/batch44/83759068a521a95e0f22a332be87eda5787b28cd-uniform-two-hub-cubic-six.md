# Uniform two-hub graphs: exact compensation and the fixed-root cubic-six bound

Ising **3.3.5**, natural research batch66 candidate, 2026-10-13 UTC.
Short name **THC**. New mathematical derivation and writing:
**/root/resume_cdf_reception**. Root assigned the research direction and
scope checks; no independent review is claimed for either role.
This author candidate has **zero new independent mathematical votes**.
The original complete critical 3D non-Gaussian conformal limit remains **OPEN**.

## 1. Statement, original law and exact scope

Let the physical graph be the complete bipartite graph with two hubs
\(h_1,h_2\) and \(n\ge2\) different leaves \(1,\ldots,n\).
Every one of its \(2n\) edges has the same finite coupling \(J>0\).
There are no hub-hub or leaf-leaf edges, no other vertices, and no field;
boundary conditions are free. Observation rates \(q_v\ge0\) may be
arbitrary finite numbers on **all** hubs and leaves. They are not required
to be equal or confined to the leaves.

Keep the original full nonnegative source and its original adaptation:
\[
 X=\sum_x w_x\sigma_x,\qquad F=Gw,\qquad
 G_{uv}=E_0\sigma_u\sigma_v,\qquad q_vF_v\le w_v.
 \tag{TH1}
\]
The algebraic result below precedes adaptation. The final probability
statement is made only for roots with \(F_k>0\), including \(q_k=0\).
No observation rate or source endpoint is deleted in applying the result.

Use the unchanged original two-current component law \(Q_k\) and its
fixed-endpoint version \(Q_{ab}\), as in CDF and RSC2. Write
\[
 T^C=\widetilde G^{\Lambda\setminus C},\quad \beta^C=G-T^C,\quad
 A=\sqrt{D_q}G\sqrt{D_q},\quad B_C=\sqrt{D_q}\beta^C\sqrt{D_q},
\]
\[
 M_C=\operatorname{tr}B_C,\quad
 \tau_C=\operatorname{tr}(B_C^2),\quad
 J_C=\operatorname{tr}(AB_C^2).
 \tag{TH2}
\]
The symbol \(J_C\) is a trace, distinct from the edge coupling \(J\).
All zero-extended deleted correlations are nonnegative. No PSD order
for \(B_C\) is assumed.

The CDF defect matrix is the full ordered sum
\[
 \mathcal K_{kx}(q)=
 \sum_{a,b,c:G_{ab}>0}q_aq_bq_cG_{ab}^2
 \operatorname{Cov}_{D\sim Q_{ab}}(T^D_{kc},T^D_{xc}).
 \tag{TH3}
\]
Repeated physical labels remain repeated labels in this formula.
On the stated uniform two-hub graph we prove
\[
 \boxed{\mathcal K_{kx}(q)\ge0\quad\hbox{for every }k,x
                  \hbox{ and every finite }q\ge0.}
 \tag{TH4}
\]
Consequently, for the original full source and adaptation in TH1,
\[
 \boxed{
 E_{Q_k}[M_C^3+3M_C\tau_C+2J_C]
 \le\frac{6[(GD_q)^3F]_k}{F_k}\le6
 \qquad(F_k>0).}
 \tag{TH5}
\]
This proves the bare upper bound \(E_{Q_k}M_C^3\le6\) on this graph
family, with **no bare-constant sharpness assertion**.

The proof also isolates a strict limitation of a proposed approach:
for \(n\ge3\), the fully distinct three-leaf sector of TH3 has a strictly
negative hub-hub entry whenever three leaf rates are positive.
All six permutations of any such leaf triple have the same negative sign.
TH4 holds because the repeated sector quantitatively dominates that
entire negative sector, not because permutation symmetrization makes it
entrywise nonnegative.

## 2. Necessary old identities and raw conventions

For integer currents use \(\omega(N)=\prod_eJ^{N_e}/N_e!\).
The two currents have parity sources \((a\triangle b,\varnothing)\),
with physically marked endpoints retained when parity sources cancel.
The component is the **full union positive-support component** of those
marks. Positive even counts are included; this is not an odd-current
support or a single chosen path.

The normalized spin partition is \(Z_H=2^{-|H|}\sum_\sigma e^{H(\sigma)}\).
The component coefficient \(W_{ab}(C)\) sums the two internal currents
whose full union component is exactly \(C\). The original raw law is
\[
 \widehat E_{ab} f=
 \sum_C W_{ab}(C)\frac{Z_{\Lambda\setminus C}^2}{Z_\Lambda^2}f(C)
 =G_{ab}E_{Q_{ab}}f.
 \tag{TH6}
\]
The left expression is used on zero channels without division. In this
connected positive-coupling graph every \(G_{ab}>0\), but this raw
convention also makes the zero-coupling boundary unambiguous.

CDF CF21, equivalently RSC2 RS19, supplies the exact algebraic identity
\[
 F_kE_{Q_k}[M_C^3+3M_C\tau_C+2J_C]
 =6[(GD_q)^3F]_k-4(\mathcal K(q)w)_k.
 \tag{TH7}
\]
This identity uses arbitrary finite rates before adaptation.
Its older DE/OC3 retained-cubic and RP/current authorship is unchanged.

For distinct vertices \(i,j\), RSC2 RS3–RS5 supplies
\[
 (1-G_{ij}^2)
 \operatorname{Cov}_{Q_{ii}}(T^D_{kj},T^D_{xj})
 =G_{ij}^2\mu_k\mu_x+L_{ij}(k,x),
\]
\[
 \mu_k=G_{kj}-G_{ij}G_{ki}\ge0,\qquad
 L_{ij}(k,x)=\widehat E_{kx}
 [ (\beta^C_{ij})^2\mathbf1_{\{i,j\notin C\}}]\ge0.
 \tag{TH8}
\]
Thus every repeated-source same-column covariance is entrywise
nonnegative on every finite graph. When \(i=j\), that column vanishes.
RSC2 also identifies \(L_{ij}\) as a conditional covariance kernel;
no full component-law association is imported here.

The source file binds the actual accepted CDF and RSC2 packages and
their review/acceptance closures. Their old votes supply no THC vote.

## 3. Spin parameters and an exact single-hub component law

Set
\[
 u=\tanh J,\quad z=\cosh(2J)>1,\quad t=\tanh(2J),\quad
 d=z^n+1,\quad \pi=\frac{z^n}{d},\quad
 b=\frac1d,\quad h=\frac{\cosh^2J}{z}=\frac{z+1}{2z}.
 \tag{TH9}
\]
Here \(h\) is a scalar retention probability, not a hub label.
For the same two-hub graph with \(m\ge0\) leaves, direct conditional
summation over its hubs gives
\[
 Z_m=\frac{z^m+1}{2},\qquad
 Z_mG_{h_1h_2}^{(m)}=\frac{z^m-1}{2}.
 \tag{TH10}
\]
For \(m=0\) these are two isolated hubs, so the second expression is zero.
The hub spins agree with probability \(\pi\). Conditional on agreement,
the leaves are independent with mean equal to that hub spin times \(t\);
conditional on disagreement their means are zero. Therefore, for
different leaves \(i,j\),
\[
 G_{h_1i}=G_{h_2i}=v:=\pi t,
 \qquad G_{ij}=r:=\pi t^2,
 \qquad 0<r<1.
 \tag{TH11}
\]

We now sum the **original integer currents** on events where the marked
component contains exactly one hub. Let \(B_s\) denote that it contains
hub \(h_s\) and excludes the other hub.

First take two different leaf sources \(a,b\). The sourced current must
connect them through a hub, so every component contains at least one hub.
On \(B_s\), its two marked leaf edges have sourced odd counts and vacuum
even counts, each contributing \(\sinh J\cosh J\).
For every other leaf, inclusion in the marked component contributes
\(\cosh^2J-1=\sinh^2J\): both counts are even and at least one is positive.
Exclusion contributes \(\cosh^2J\), from the two vacuum currents on its
edge to the surviving hub in the complement. All crossing counts are zero.
These factors sum to \(z\) at each of the \(n-2\) other leaves.

Thus the raw mass of \(B_s\) is
\((\sinh J\cosh J)^2z^{n-2}/Z_n^2\). Dividing by the original
\(G_{ab}=r\), and using TH9–11, gives the exact law
\[
 Q_{ab}(B_1)=Q_{ab}(B_2)=b.
 \tag{TH12}
\]
Conditionally on either branch, every other leaf is retained in the
complement independently with probability \(h\).
This independence is derived only inside this exactly summed event;
it is not an association assertion for the full current law.

Next let the sources be a hub \(h_s\) and a leaf \(a\).
The only possible single-hub branch is \(B_s\). Its marked edge has
weight \(\sinh J\cosh J\); each of the other \(n-1\) leaves again
has the two weights above. Division by the original \(G_{h_sa}=v\) gives
\[
 Q_{h_sa}(B_s)=p:=2b.
 \tag{TH13}
\]
The remaining leaves again have independent retention probability \(h\).
Finally, with two hub sources, both hubs belong to the marked component.

Whenever both hubs are deleted, the complement consists of isolated
leaves. Whenever exactly one hub is retained, the complement is a star
with its retained leaves, each edge still having coupling \(J\).
In that star the hub-to-leaf correlation is \(u\), and the correlation
between two different retained leaves is \(u^2\).
All these statements include every even integer count and complement
partition factor; no support event has been substituted for its law.

## 4. Complete classification of distinct-source covariances

Fix \(a\ne b\), and first suppose \(c\notin\{a,b\}\).
Three elementary cases dispose of all endpoint coincidences:

* If \(k\) or \(x\) is a marked source, its deleted-correlation variable
  is zero.
* If \(k=x\), the covariance is a variance and is nonnegative.
* If \(k=c\), then \(T^D_{cc}=\mathbf1_{\{c\notin D\}}\), and
  \(T^D_{xc}\) vanishes on its complement. Hence
  \[
  \operatorname{Cov}(T^D_{cc},T^D_{xc})
  =Q_{ab}(c\in D)E_{Q_{ab}}T^D_{xc}\ge0.
  \tag{TH14}
  \]
  The same applies when \(x=c\).

It remains to treat different \(k,x\), each outside \(\{a,b,c\}\).
The following table lists all possibilities with potentially nonzero
covariance. Every leaf letter displayed within a row is a different
physical vertex. A row needing more leaves than are present is empty.

| Source pair | Column \(c\) | Roots \(k,x\) | Exact covariance |
|---|---|---|---|
| two leaves | third leaf | both hubs | \(-u^2b^2h^2\) |
| two leaves | third leaf | hub, other leaf | \(u^3bh^2(1-2bh)\) |
| two leaves | third leaf | two other leaves | \(2u^4bh^3(1-2bh)\) |
| two leaves | hub | two other leaves | \(u^2bh^2(1-b)\) |
| hub and leaf | other leaf | other hub, other leaf | \(u^3ph^2(1-ph)\) |
| hub and leaf | other leaf | two other leaves | \(u^4ph^3(1-ph)\) |
| hub and leaf | other hub | two other leaves | \(u^2ph^2(1-p)\) |

For completeness, the table follows directly from the original branch
laws, not from an enumeration program. With two leaf sources and third
leaf \(c\), write \(R_i\) for its retention indicator on either branch.
Then
\[
 T^D_{h_1c}=u\mathbf1_{B_2}R_c,\quad
 T^D_{h_2c}=u\mathbf1_{B_1}R_c,\quad
 T^D_{ic}=u^2\mathbf1_{B_1\cup B_2}R_iR_c
 \quad(i\ne a,b,c).
 \tag{TH15}
\]
Each branch has probability \(b\); its independent indicators have mean
\(h\). The first three rows follow by multiplying these variables and
subtracting the products of their means.
For hub column \(c=h_1\), the other hub-to-column correlation is zero,
and for remaining leaves \(T^D_{ic}=u\mathbf1_{B_2}R_i\).
This proves the fourth row and the unlisted zero case involving the other hub.

With source pair \(h_1,a\), let \(B=B_1\), of probability \(p\).
For leaf column \(c\), the nonzero variables are
\(T^D_{h_2c}=u\mathbf1_BR_c\) and
\(T^D_{ic}=u^2\mathbf1_BR_iR_c\); for hub column \(c=h_2\),
they are \(T^D_{ic}=u\mathbf1_BR_i\).
These yield the last three rows. Two hub sources leave an edgeless
complement, so all remaining off-diagonal variables are zero.
There are no other source or root types in this graph.

Since \(0<2b=p<1\) and \(0<h<1\), every table entry except the
hub-hub row is nonnegative. If \(c=a\) or \(c=b\), the entire column
vanishes. When \(a=b\), TH8 already proves entrywise nonnegativity.
This completes every coincidence and all ordered-slot types in TH3.

## 5. The negative distinct sector and exact repeated compensation

Define the strictly positive scalar
\[
 N=r^2u^2b^2h^2=\frac{\pi^2t^6}{4d^2}>0,
 \tag{TH16}
\]
where \(uh=t/2\). For any three different leaves, the corresponding
weighted covariance factor in TH3 at \((h_1,h_2)\) is exactly \(-N\).
It is unchanged by every permutation of the three leaf slots.
For \(n=2\), TH16 is still a convenient positive scalar, but there is
no fully distinct three-leaf contribution to interpret.

For different leaves \(i,j\), set
\[
 R=\operatorname{Cov}_{Q_{ii}}(T^D_{h_1j},T^D_{h_2j}).
\]
Leaf and hub symmetry makes \(R\) independent of the chosen different
leaves. In TH8 the two means equal \(v(1-r)\). Its square kernel is exact:
any component under the raw \(\widehat Q_{h_1h_2}\) contains both hubs.
If it avoids \(i,j\), those leaves are isolated in the complement, so
\(\beta^C_{ij}=r\). Avoiding both leaves forces all their incident
current counts to zero. The remaining two currents are exactly the
original hub-sourced and vacuum pair on the graph with \(n-2\) leaves.
Using TH10, with no connectivity or parity substitution, gives
\[
 L_{ij}(h_1,h_2)
 =r^2\frac{Z_{n-2}^2G_{h_1h_2}^{(n-2)}}{Z_n^2}
 =r^2\frac{z^{2n-4}-1}{d^2}.
 \tag{TH17}
\]
In particular this is zero at \(n=2\), as it must be when the reduced
hubs are disconnected.

Substitution into the already proved RSC2 identity TH8 now yields
\[
 R=\frac{r^2v^2(1-r)^2+r^2(z^{2n-4}-1)/d^2}{1-r^2},
 \qquad
 \boxed{\frac RN=4\sum_{j=1}^{n-1}z^{2j}.}
 \tag{TH18}
\]
Here is an explicit check of the simplification. Put \(a=z^{n-2}\),
\(y=z^2\), so \(d=ay+1\), \(r=a(y-1)/d\), and
\(1-r^2=(a+1)(2ay-a+1)/d^2\).
After inserting TH11, TH16 and TH17, the only polynomial cancellation is
\[
 a^2y(y-1)(a+1)+(a-1)(ay+1)^2
 =(a^2y-1)(2ay-a+1).
\]
Thus \(R/N=4y(a^2y-1)/(y-1)
=4z^2(z^{2n-2}-1)/(z^2-1)\), the finite geometric sum in TH18.
All denominators are positive for the stated finite \(J>0\).

## 6. Arbitrary original rates, all roots and the retained bound

Only leaf rates enter the following two ordered sums:
\[
 S_{\rm rep}=\sum_{i\ne j}q_i^2q_j,
 \qquad
 S_{\rm dist}=\sum_{i,j,\ell\ {\rm all\ distinct}}q_iq_jq_\ell.
 \tag{TH19}
\]
Every unordered leaf triple satisfies
\(\sum_{\rm six\ ordered\ pairs}q_i^2q_j\ge6q_iq_jq_\ell\)
by the arithmetic-geometric mean inequality, including zero rates by
continuity. Summing over triples counts each ordered pair \(n-2\) times:
\[
 S_{\rm dist}\le(n-2)S_{\rm rep}.
 \tag{TH20}
\]
For \(n=2\), both the distinct sum and the right coefficient are zero.

At the hub-hub entry, all fully distinct triples containing a hub
give zero: if that hub is a source, one variable is zero; if it is
the column, the other hub-to-column variable is zero because the
source-leaf pair must delete at least one hub.
The different-leaf repeated-source triples contribute exactly
\(R S_{\rm rep}\), with coefficient one for each \((i,i,j)\).
The placements \((i,j,i)\) and \((j,i,i)\) have their column deleted
and contribute zero. Repeated triples involving hub rates contribute
a remaining term \(E_{\rm hub}(q)\ge0\) by TH8.

Therefore the full original ordered contraction is
\[
 \mathcal K_{h_1h_2}(q)
 =R S_{\rm rep}-N S_{\rm dist}+E_{\rm hub}(q),
 \qquad E_{\rm hub}(q)\ge0.
 \tag{TH21}
\]
For rates supported on leaves the extra term is exactly zero.
Using TH18–20 gives the quantitative compensation
\[
 \mathcal K_{h_1h_2}(q)
 \ge N\left[4\sum_{j=1}^{n-1}z^{2j}-(n-2)\right]S_{\rm rep}
 \ge N(3n-2)S_{\rm rep}\ge0.
 \tag{TH22}
\]
Every other off-diagonal entry is nonnegative term by term by Section4
and TH8. Diagonal entries are sums of nonnegative variances.
This proves TH4 for arbitrary rates on the entire original graph.

For every original full source \(w\ge0\), TH4 implies
\((\mathcal K(q)w)_k\ge0\), with all original endpoints retained.
Apply the exact old identity TH7 and only then use adaptation:
\[
 GD_qF\le Gw=F,
 \qquad (GD_q)^3F\le F.
 \tag{TH23}
\]
This proves TH5 for every \(F_k>0\). No division by a rate, no special
root law and no averaging over roots are introduced. The traces
\(M_C,\tau_C,J_C\) are nonnegative by their original entrywise sums,
so the stated bare third-moment consequence follows.

If \(w=0\), no normalized \(Q_k\) is formed and raw identities remain.
All-zero rates give a zero retained cubic. Zero hub or leaf rates are
already covered by the polynomial contractions. The case \(J=0\)
has an edgeless positive-coupling graph and is covered by CDF's forest
result (or its raw singleton law), without evaluating the ratios above.
Likewise the two-hub graph with at most one leaf is a forest and needs
no new THC proof. Nonuniform positive edge couplings are not claimed.

## 7. A precise obstruction and the remaining general problem

For \(n\ge3\), the entire fully distinct sector at the hub-hub entry
is \(-N S_{\rm dist}\), which is strictly negative when at least three
leaf rates are positive. This persists after every ordered permutation.
It can occur in the unchanged full-positive adapted class: take
\(w_v=1\) at every vertex and a common positive rate at most
\(1/\max_vF_v\). Then every slot is active and \(qF\le w\), but this
fully distinct sector remains strictly negative.

This disproves an entrywise nonnegative representation of that sector
alone as a sum of nonnegative kernels. It does **not** disprove PSD of
the sector, which is still a sum of covariance matrices, and it does
not disprove entrywise nonnegativity of the full defect. TH21–22 prove
the opposite for this family by keeping all repeated terms.
Nor is it a counterexample to the general fixed-root bare or retained
constant six. The general finite-graph aggregate sign remains OPEN.

CDF already gave a negative individual \(K_{2,3}\) summand; it did not
discard or evaluate the other ordered slots. RSC2 supplied the general
repeated-slot compensation. The new steps here are the complete original
single-hub branch law, the full covariance classification, the exact
ratio TH18 and its domination of the entire distinct sector for all
rates, yielding the full fixed-root two-hub graph-family theorem.
The source identities, forest six bound, full-source averaged bound and
forest WPT sharpness retain their earlier authorship.

This graph family has many cycles as \(n\) grows, but it is not an
exhaustion of cubic nearest-neighbor boxes. No theorem about the original
full Gaussian observation on general three-dimensional boxes is inferred.
No bound under the original pair Gram law \(\Pi_0\), no positive-time
exit or moving Hessian payment, and no original fourth-amplitude or
conformal-limit conclusion follows merely from TH5.
All original mesh, Schwartz-test, pure-power, uniqueness, non-Gaussian,
Schwinger, OS, clustering and conformal requirements remain OPEN.

## 8. Formation and completion protocol

The author first reread the actual RSC2 main437 and CDF CF1–7,
CF10–21 and the precise original K23 obstruction. The new calculations
were carried out by hand from those exact definitions and the original
integer-current factorization. Root received the completed derivations
and requested completion of every root/slot case before forming this
candidate. No prospective THC independent reviewer supplied a formula,
proof or repair. Separate work on candidate65 was not opened or used.

No mathematical program, simulation, enumeration, CAS or old checker
was run. Python, where used, is invoked only through uv for administrative
text, JSON, paths, bytes, hashes, LF and times. AGENTS2 is not read.
Only these new THC author objects and own scratch controls are written;
CDF, RSC2, all other units, repository navigation and remote are unchanged.

After saving, the author must actually FULL-read the final main and source,
then freeze and actually FULL-read the final freeze, recheck the exact
direct inputs, and hand off the frozen three with their actual identities.
A new complete nonauthor review and actual author reception are still
required. No old vote, future read, acceptance or publication is presigned.
