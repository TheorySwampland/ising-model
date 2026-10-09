# Edge-field handoff

Unit Ising 3.3.9. Batch 08. Author: root (Lacia). Date: 2026-10-09 UTC.
Manuscript: [edge-field.md](../work/edge-field.md).

## Proven result

EF1–EF12 are analytic consequences of the already adopted finite fourth-Ursell coupling order. The new step is to differentiate that order into a four-set pair-extraction inequality, then use the exact positive-field polynomial. At most five field sites leave at most three sites after a selected pair is removed; their complete even partition polynomial therefore has only degrees zero and two.

This proves a sharp actual real-pressure comparison in a precisely limited source class. It does not extend the three-site or five-site field support to macroscopic geometric blocks, assert a derivative comparison from a pressure inequality, or adopt the unrestricted EF13 coefficient hypothesis. All coefficients use the actual intermediate zero-field ferromagnet, and all pressure differences use the actual field tilt.

The root contributed the original-coupling eight-bridge counterexample to the multi-terminal manuscript separately. That contribution is not an independent review of the multi-terminal proof. The present EF manuscript is independently reviewed by patch_response, who did not contribute to its field-polynomial derivation.

## Source and failed route

The root read the complete unit target and repository guide at the beginning of this batch. The adopted FT input was authored by root and independently reviewed in batch 07. Its finite coupling-order proof credits Defect and covers the repeated edge/source incidences needed here. GKS and the positive-source real response bound are already reviewed interfaces, not newly claimed original literature reads.

The initial question was whether the all-field estimate
\[
G_e(h w)-G_e(0)\le \tfrac12h^2\operatorname{Cov}_0(M^2,\eta_e)
\]
could hold for every positive source. FT gives the correct negative fourth Taylor coefficient, but does not control the entire real ray from that fact alone. A search about field-square concavity returned old GHS and correlation-paper pointers, without a theorem adopted for this stronger assertion. No repeated audit of the unresolved general zero-order chain was made.

The exact finite polynomial then gave the proven support-size restriction and the sufficient general coefficient question EF13. Six field sites are the first missing level. The current evidence does not settle that level.

## One exploratory run

A single inline command using uv run python executed the body below. It enumerated every spin configuration within each of 320 deterministically selected finite ferromagnets, of six or eight vertices. It tested eight positive source fields divided by the source standard deviation. Couplings were nonnegative, fields used the actual tilted Ising weights, and the seed was fixed.

No tested ratio exceeded one. The largest ratio was 0.9999884737866702, at a small field in a disconnected three-dimer example. This is a floating-point exploratory result, not an interval certificate, a theorem check of the whole parameter domain, or evidence of a critical amplitude. The calculation was not rerun after materializing this record. The analytic proof of EF1–EF12 does not use the numerical outcome.

Recorded output:

    models_tested: 320
    violations_found: 0
    largest_ratio: 0.9999884737866702
    trial: 173
    vertices: 6
    edges: [[0,3],[1,4],[2,5]]
    tanh_couplings: [0.02,0.4,0.9]
    source: [0.2,5,0.2,0.2,2,0.2]
    tested_edge_index: 0
    normalized_field: 0.125
    bare_field: 0.020485308026906575
    variance: 37.2336
    g_zero: 0.019999999999999966
    second_response: 0.07996799999999926
    g_field: 0.020016779006032104

Exact saved Python body:

    import itertools, math, random, json
    rng = random.Random(33908)
    records=[]
    best=(-1,None)
    for trial in range(320):
        n=6 if trial%3 else 8
        vertices=list(range(n))
        edges=[(i,j) for i in vertices for j in vertices if i<j and ((i+j)%2 or trial%5==0) and rng.random()<0.48]
        if not edges: edges=[(0,1)]
        ts=[rng.choice([0.02,0.1,0.2,0.4,0.7,0.9]) for e in edges]
        ws=[rng.choice([0,0.2,1,1,2,5]) for i in vertices]
        if not any(ws): ws[0]=1
        states=[]
        for spin in itertools.product([-1,1],repeat=n):
            bonds=[spin[i]*spin[j] for i,j in edges]
            weight=math.prod(1+t*b for t,b in zip(ts,bonds))
            m=sum(w*s for w,s in zip(ws,spin))
            states.append((m,bonds,weight))
        z0=sum(w for m,b,w in states)
        var=sum(w*m*m for m,b,w in states)/z0
        gs=[sum(w*b[k] for m,b,w in states)/z0 for k in range(len(edges))]
        cs=[sum(w*m*m*b[k] for m,b,w in states)/z0-var*gs[k] for k in range(len(edges))]
        for normalized in [0.125,0.5,1,2,3,5,8,12]:
            h=normalized/math.sqrt(var)
            max_arg=max(h*m for m,b,w in states)
            fieldw=[w*math.exp(h*m-max_arg) for m,b,w in states]
            zh=sum(fieldw)
            for k,e in enumerate(edges):
                if cs[k]<=1e-10: continue
                gh=sum(fw*st[1][k] for fw,st in zip(fieldw,states))/zh
                denominator=h*h*cs[k]/2
                ratio=(gh-gs[k])/denominator
                if ratio>best[0]:
                    best=(ratio,dict(trial=trial,n=n,edges=edges,tanh_couplings=ts,source=ws,edge=k,normalized_field=normalized,bare_field=h,variance=var,g_zero=gs[k],second_response=cs[k],g_field=gh))
                if ratio>1.0001:
                    records.append(dict(ratio=ratio,**best[1]))
                    break
            if records: break
        if records: break
    print(json.dumps({'purpose':'Exploratory finite-graph test of G_e(hw)-G_e(0) <= h^2 Cov_0(M^2,eta_e)/2. No claim of proof.','models_tested':trial+1,'violations_found':len(records),'largest_ratio':best[0],'witness':best[1]},indent=2))

No new mathematical theorem follows from absence of a numerical violation. No original small-graph checker was imported or rerun.

## Next gate

Settle the six-distinct-site coefficient bound EF13 or produce an exact finite counterexample. If it is false, inspect whether its failure also violates the full real-field inequality after the partition denominator is retained; the coefficient condition is sufficient, not asserted necessary. A proof for all even source subsets would supply a new actual-source pressure transfer. It would still require a separate positive critical nonlinear amplitude.
