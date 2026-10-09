# B13 cycle development record

Unit: Ising 3.3.6. Contributor: /root/b13_cycle. Date: 2026-10-09 UTC. Old mathematical files and all peer units were read-only.

## Direction and exact boundary

The assignment started from published B12 commit 009526ef8b64a2f777a3fdf6db9b485290c2c8dd and read-only intake ed22ecdeca7b5bc0ad36ad5cde4c2b12efe612e0. Root AGENTS.md and the complete unit ENTRY.md, input/problem.md and input/README.md were read before mathematical work. The complete B12 UC, AO and FC manuscripts and their independent reviews, and B11 LF and VO with complete reviews, were read. The original critical full-mesh non-Gaussian conformal-limit target remains open.

The parent requested a many-cycle extension of the original source budget, starting with variable articulation values or a valid block compensation. B12 had already excluded a fixed anchored subtraction and a bounded positive cover by original physical forests. Neither old failure was re-executed.

Peer 3.3.4 CT and its entire original review were read at the fixed intake ref, and their full bytes, Git blobs and SHA256 hashes are in [the peer archive](../input/batch13-cycle-peer-intake.json). That proof gives factor two on triangle cacti and on the explicit union-of-source-and-observer at-most-three-port reduction. It does not cover arbitrary full-source long-cycle cacti. B26 and B27 outputs were fetched; a combined read was partially truncated. Complete heading and cactus/cycle keyword routing was then inspected. Those summaries supply no adopted theorem. A first fetch of a guessed peer output/continuation.md returned 404; complete-tree discovery located the actual paths without modifying a peer file.

## New exact mechanism

A periodic Gaussian formula for the cycle covariance and its rank-one square correction was derived during the present exploration. Subsequent inspection of the B12 linear development note showed that these formulas had already been saved there as unadopted preliminary algebra. The new manuscript credits that earlier record, reconstructs the formulas fully, and does not call them a new discovery.

The useful next step is that \(Q_{t^2}\mathbf1>0\). Sherman–Morrison therefore subtracts a positive rank-one matrix from a precision with nonpositive off-diagonal entries. The actual overlap precision of every heterogeneous cycle is consequently an M-matrix. Exact articulation gluing changes only diagonal entries, giving the same sign on every finite cactus.

Two source columns then give
\[
 Q\sqrt{c_{\cdot x}c_{\cdot y}}\ge0
\]
by weighted Cauchy–Schwarz. A more informative derivation from \(Qc=I\) gives
\[
 (QF^2)_i=w_iF_i+
 \frac12\sum_{j\ne i}(-Q_{ij})
 \sum_{x,y}w_xw_yG_{ix}G_{iy}
 \left(\frac{G_{jx}}{G_{ix}}-\frac{G_{jy}}{G_{iy}}\right)^2.
\]
All ratios stay within a positive connected component. The peer CT Schur-window mechanism then keeps the complete external source and proves nonnegative window charge. Thus the raw precision energy equals the positive/diagonal/obstacle optimum on every cactus window. The physical obstacle is already the unique minimizer, so allowing a larger articulation value cannot lower the optimum in this class.

The resulting complete manuscript is [batch13-cycle-positive-charge.md](../work/batch13-cycle-positive-charge.md), CQ1–CQ25 and Sections 1–7, frozen at 23517 bytes and SHA256 **9687cbca1ecfeb94950f7ca9310142e03aaa285d9a0e4d661144d3a17dd8489e**. A complete author self-read caught only the need to state the original m, d, X-prime and delta definitions explicitly and to distinguish raw p from normalized s in the articulation sentence; both were clarified before this freeze. No independent review is claimed here.

No factor-two or factor-32 budget for an unrestricted multi-cycle cactus was derived. CQ24 combines the new charge sign with the old UC factor 32 only in UC's original unicyclic scope. The outstanding energy is the positive source-response-ratio variance in CQ6, which must be compared with the original fourth deficit using a new compensation.

## Four bounded exploratory executions

All four executions used **uv run --no-project python** in scratch and NumPy. They were new exploratory calculations for specific unproved sign hypotheses, not old checker reruns. Their output is not a proof premise and does not extend the final theorem beyond cacti. No exact rational certificate or proof of a universal sign was inferred from a small numerical residual.

### First execution: pair-charge sign on heterogeneous cycles

The following body was executed once under a Python here-document with **uv run --no-project python**:

```python
import numpy as np
rng=np.random.default_rng(332613)
worst=(0,None)
for n in (4,5,6,8,12,30):
 for trial in range(60):
  t=np.exp(-np.exp(rng.uniform(-5,2,n)))
  P=np.prod(t);G=np.empty((n,n))
  for i in range(n):
   for j in range(n):
    a=1.;k=i
    while k!=j:a*=t[k];k=(k+1)%n
    G[i,j]=(a+P/a)/(1+P)
  c=G*G
  for x in range(n):
   for y in range(x+1,n):
    v=G[:,x]*G[:,y];b=np.linalg.solve(c,v)
    if b.min()<worst[0]:worst=(float(b.min()),(n,trial,x,y,t.tolist(),b.tolist()))
  if worst[0]<-1e-7:break
 if worst[0]<-1e-7:break
print(worst)
```

The smallest printed entry was \(-1.5285309784833303\times10^{-14}\), at n=30, trial 29 and pair (21,22), with two endpoint charges near 0.49859476677665. This was not an exact negative charge or a counterexample. It prompted an exact sign proof rather than additional precision sweeps.

### Second execution: endpoint contribution

```python
import numpy as np
rng=np.random.default_rng(331602)
worst=(1,None)
for n in (4,5,8,15):
 for trial in range(60):
  t=np.exp(-np.exp(rng.uniform(-5,2,n)));P=np.prod(t);G=np.eye(n)
  for i in range(n):
   for j in range(i+1,n):
    a=np.prod(t[i:j]);G[i,j]=G[j,i]=(a+P/a)/(1+P)
  for x in range(n):
   for y in range(x+1,n):
    b=np.linalg.solve(G*G,G[:,x]*G[:,y]);r=min(b[x],b[y])/G[x,y]
    if r<worst[0]:worst=(float(r),(n,trial,x,y,t.tolist(),b.tolist(),float(G[x,y])))
print(worst)
```

The smallest printed endpoint ratio was 0.5003087894216061, at n=4, trial 38, pair (1,3). This suggested a half-endpoint bound, but no separate endpoint theorem is needed or claimed in the final manuscript. The general geometric-mean argument and exact CQ4 superseded this candidate.

### Third execution: overlapping-cycle lattice patches

```python
import numpy as np,itertools
for shape in ((2,3),(2,4),(3,3),(2,2,2)):
 vs=list(itertools.product(*[range(n) for n in shape]));n=len(vs);es=[(i,j) for i in range(n) for j in range(i) if sum(abs(a-b) for a,b in zip(vs[i],vs[j]))==1]
 spins=np.array(list(itertools.product((-1.,1.),repeat=n)));prods=np.array([spins[:,i]*spins[:,j] for i,j in es])
 for t in (.1,.22,.5,.8):
  z=np.prod(1+t*prods,axis=0);z/=z.sum();G=spins.T@(z[:,None]*spins);Q=np.linalg.inv(G*G);Qoff=Q-np.diag(np.diag(Q));i,j=np.unravel_index(Qoff.argmax(),Q.shape)
  print(shape,t,float(Qoff.max()),vs[i],vs[j])
```

Each of the sixteen printed maxima was zero because the explicitly zeroed diagonal dominated all off-diagonal entries. This supplied no counterexample on these specific small uniform patches. It proves no sign in a growing cubic box, at critical coupling or for general overlapping cycles.

### Fourth execution: a general finite-graph sign scout

```python
import numpy as np,itertools
rng=np.random.default_rng(131313);n=8;spins=np.array(list(itertools.product((-1.,1.),repeat=n)));es=list(itertools.combinations(range(n),2));prods=np.array([spins[:,i]*spins[:,j] for i,j in es]);best=-100
for k in range(150):
 ts=np.where(rng.random(len(es))<.45,np.exp(-np.exp(rng.uniform(-3,2,len(es)))),0)
 z=np.prod(1+ts[:,None]*prods,axis=0);z/=z.sum();G=spins.T@(z[:,None]*spins);Q=np.linalg.inv(G*G);np.fill_diagonal(Q,-100);s=Q.max()
 if s>best:best=s;rec=(k,np.unravel_index(Q.argmax(),Q.shape),ts.tolist())
 if s>1e-7:break
print(best,rec)
```

The largest printed off-diagonal entry was \(5.1785143223643\times10^{-13}\), at trial 68 and pair (7,5). This was retained only as a numerical outcome; it is not a counterexample or a general sign proof. No follow-up scan was run, since the exact cactus proof had already identified a complete valid class.

## Literature and source limits

A bounded search about Ising inverse correlations and M-matrices found older cactus thermodynamics and a preprint titled “Total positivity in structured binary distributions.” The result snippet routed to arXiv:1905.00516 and mentioned a palindromic-cycle correlation statement. The 2021 primary article [Lauritzen–Uhler–Zwiernik, DOI 10.1214/20-AOS2007](https://doi.org/10.1214/20-AOS2007), was opened at its author-hosted [PDF](https://web.math.ku.dk/~lauritzen/papers/AOS2007.pdf). The introduction and symmetric-binary passages were inspected; the complete 24-page article was not read. A direct fetch of https://arxiv.org/pdf/1905.00516v1 failed. The snippet is not adopted as a theorem, and no equivalence between general Ising association and an inverse-covariance sign is asserted.

The main is self-contained on its new matrix and graph steps. VO supplies only its exact finite optimization and original-source bit consequences. UC supplies only its already reviewed unicyclic constant. AO supplies the old exact gluing identity, reconstructed in the new proof. Peer CT supplies its established source-window Schur interpretation, again displayed in full. No new external theorem is a mathematical premise.

The first attempt to write this development note failed at JavaScript parsing, before any tool or file mutation occurred; it was caused by literal backticks in a template. This successful version uses explicit code-fence concatenation. That administrative error was not a mathematical execution and changed no frozen file.

## Review handoff

Root received the complete frozen manuscript and hash after the self-read. Root supplied no formation step for CQ. The full nonparticipant review remains a separate required record. The contributor is next assigned the independent spatial current-domain manuscript; any review of that paper is separate from this author's CQ development and will not certify CQ itself.

