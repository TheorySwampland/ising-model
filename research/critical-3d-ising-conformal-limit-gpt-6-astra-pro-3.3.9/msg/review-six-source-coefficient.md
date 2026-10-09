# Independent review: six-source coefficient follow-up

Unit: **Ising 3.3.9**. Batch 08. Reviewer: patch_response.
Author of the mathematical note and probe: cycle_scale. Date: 2026-10-09 UTC.

Reviewed the complete original note, Python script and JSON result. Their canonical archive paths are [work/six-source-coefficient.md](../work/six-source-coefficient.md), [tools/six-source-coefficient-probe.py](../tools/six-source-coefficient-probe.py), and [output/six-source-coefficient-probe.json](../output/six-source-coefficient-probe.json). The probe was not executed, imported or rerun during this review.

## Disposition

**Mathematics: PASS for both stated subclasses at every even source cardinality.** The displayed general two-current identity is valid with the zero-normalizer convention stated below. No proof of the general six-source coefficient inequality is supplied or certified.

**Code: PASS for the exact finite coefficient comparison and the stated candidate class.** The implementation compares the two sides of EF13 after multiplication by \(Z^3\), using exact Python integers. This is a static implementation review, not an independent replay of the saved 3,500-trial run.

**Archive: PASS.** The note and JSON are byte-identical copies of their scratch originals. The script differs in exactly one output-path line; forward and reverse replacement both recover byte identity. The archived JSON remains the result of the original run, not an execution of the canonical script by this reviewer.

## 1. Complete identities

All three originals were read from /workspace/scratch/4c66b6323be0/.

| Original scratch filename | Bytes / LF | SHA256 |
| --- | --- | --- |
| ising-six-source-coefficient-note.md | 5,679 / 85 | c0789f98aa2a4b8540803e2679e3e689d5ddd5c493f0cd70fc3965c7f51f95cd |
| ising-six-source-coefficient-probe.py | 3,220 / 82 | 062d3a6693a2ad550ec227223e3dca2ff0f62ddb8a8dac08f6750566b68371d0 |
| ising-six-source-coefficient-probe.json | 411 / 24 | 5652169349b7d240fcf912dc7de547aa74363b8278c7306387aaa14d6862a28c |

Their respective Git blob hashes are:

- Note: a6a3432cdfa4c7575e2caf4947d56b6048ac1eef.
- Original script: 24022a4a2ab6479d4c2c8769bd7f1e47523cb799.
- JSON: 3be02d58f0848c1cbc0f65c221b3bf62cfdcec75.

The archived note and JSON retain precisely those sizes and identities. The canonical script has 3,221 bytes / 82 LF, SHA256 03abe5124963758a05def195f853f69125ba20839362497596bc648492c0b310, and Git blob 6289743795a1c675eeb63348855cd922c35d748a.

The unique original line was:

    output = Path("/workspace/scratch/4c66b6323be0/ising-six-source-coefficient-probe.json")

The unique canonical replacement is:

    output = Path(__file__).resolve().parents[1] / "output/six-source-coefficient-probe.json"

The reviewer checked that each line occurs exactly once and that this replacement accounts for every changed byte. It makes the output location relative to the archived unit while preserving the graph sampling, evaluation and result serialization.

## 2. Mathematical reconstruction

Write \(g=G_{uv}\), \(C_e(A)=G_{A\triangle\{u,v\}}-gG_A\).

### Both endpoints in the source set

If \(A=B\cup\{u,v\}\) disjointly, then
\[
 C_e(\{u,v\})G_B-C_e(A)
 =(1-g^2)G_B-(G_B-gG_A)
 =g(G_A-gG_B)\ge0.
\]
Here \(g\ge0\) and \(G_A-gG_B\ge0\) by GKS. Every other pair term in EF13 is nonnegative. This proves the claimed subclass independently of the graph geometry, coupling strength and even cardinality of \(A\).

### An actual bridge, including its zero-coupling derivative

Deleting the bridge leaves independent zero-field blocks. With \(t=\tanh J_e\), their coupling factor is \(1+t\sigma_u\sigma_v\); its expectation under the decoupled law is one. This includes the normalization needed for the exact bridge formulas.

If the source counts on both sides are even, the field-free source moment is independent of \(t\), so \(C_e(A)=0\). If both counts are odd, only the bridge term survives, giving
\[
 G_A=tP_LP_R,\qquad C_e(A)=(1-t^2)P_LP_R.
\]
Same-side pair correlations have zero bridge derivative. For a cross pair, that derivative is
\((1-t^2)G_L(ui)G_R(vj)\). Removing one source from each odd side makes both remaining counts even, so the corresponding remaining-source moment factorizes without a bridge term. The entire EF13 right side is therefore
\[
 (1-t^2)
 \left[\sum_{i\in A_L}G_L(ui)G_L(A_L\setminus\{i\})\right]
 \left[\sum_{j\in A_R}G_R(vj)G_R(A_R\setminus\{j\})\right].
\]

Each bracket dominates its \(P\) factor. If the edge endpoint is itself a source, its own summand already equals \(P\). Otherwise set \(S=\{u\}\cup A_L\). In a current with boundary \(S\), every support component contains an even number of sources. Thus the component of \(u\) contains another source \(i\in A_L\). In the union of that current with a sourceless current,
\[
 1\le\sum_{i\in A_L}\mathbf1_{\{u\leftrightarrow i\}}.
\]
Ordinary switching gives
\[
 G_S\,P^{S,\varnothing}(u\leftrightarrow i)
 =G_{ui}G_{S\setminus\{u,i\}},
\]
so summing proves the pairing bound used in the note. The same argument applies on the other side. This verifies the bridge subclass at every finite coupling, and at \(t=0\) for a prospective bridge between initially disconnected blocks.

The current probabilities in this argument, and in the general-current paragraph of the note, are understood only when their source partition functions are positive. If \(G_S=0\), the pairing bound is trivial by nonnegativity. For the note's disjoint-endpoint covariance identity with \(S=A\cup\{u,v\}\), GKS and \(G_S=0\) force \(C_e(A)=0\). That case is treated directly rather than assigning a probability to a zero-normalized current law. This convention is needed for disconnected or zero-bond examples; it changes neither subclass theorem nor the code.

When \(G_S>0\), switching the pair \(\{u,v\}\) gives
\[
 G_{uv}G_A=G_S P^{S,\varnothing}(u\leftrightarrow v),
\]
and hence the note's avoidance representation of \(C_e(A)\). On its avoidance event, each endpoint component contains an odd number of source marks from \(A\). The note correctly stops before claiming that adding and switching an additional current preserves this separation. No general injection, remainder order or six-cumulant implication is adopted.

## 3. Exact implementation

The configuration integer \(s\in\{0,\ldots,255\}\) represents \(\sigma_i=(-1)^{s_i}\). The precomputed pair sign equals \(\sigma_i\sigma_j\). Each retained bond contributes the positive integer
\[
 100+a\sigma_i\sigma_j,\qquad 0<a<100.
\]
Up to a configuration-independent factor this is the Ising weight with \(\tanh J=a/100\). Omitted bonds have coupling zero.

The iterative sum/difference butterflies implement the unnormalized Walsh transform. Its entry at mask \(B\) is exactly
\[
 m_B=\sum_\sigma W(\sigma)\sigma_B.
\]
In particular \(Z=m_0>0\). No division or floating-point approximation enters the moment calculation.

The script uses \(A=63\), \(e=192\), and the 15 two-bit masks \(p\subset A\). Symmetric difference of spin labels is bitwise XOR. Thus its covariance numerator is
\[
 m_{A\triangle e}Z-m_A m_e=Z^2 C_e(A).
\]
Its displayed left numerator multiplies this by \(Z\); its right numerator sums
\[
 (m_{p\triangle e}Z-m_pm_e)m_{A\setminus p}
 =Z^3 C_e(p)G_{A\setminus p}.
\]
Consequently the integer gap returned by the function is exactly \(Z^3\) times the EF13 right side minus left side. Testing a negative gap is an exact counterexample test. Presence of the target edge is unnecessary for this covariance derivative, so both an actual edge and a prospective edge at coupling zero are covered.

The best nontrivial relative gap uses only cases with a strictly positive left numerator. Cross-multiplication compares the fractions exactly. The JSON's zero numerator and positive denominator at trial 140 are consistent with this bookkeeping; trivial zero-left-side cases remain in the trial count but are excluded from that minimum.

## 4. Actual tested range and output boundary

There are eight spins, six fixed distinct sources \(0,\ldots,5\), and two distinct ports \(6,7\) outside the source set. The 28 candidate graph edges are sampled with a trial-level density chosen from \(0.18,0.3,0.5,0.72,1.0\). A trial-level choice among three listed transmission arrays determines the allowed integers \(a\). Repeated entries in an array intentionally change sampling probabilities. The seed is 3398006 and the loop bound is 3,500.

This includes arbitrary sampled simple graphs on those eight vertices, possibly disconnected, with the finite rational transmissions in the listed arrays. It does not require all trials to be connected, nontrivial or mutually distinct. It does not test an edge with exactly one endpoint in the source set, additional unmarked exterior vertices, all eight-spin couplings, or all six-source configurations in arbitrary graphs.

The random graph selection uses ordinary pseudorandom floating-point threshold comparisons, and the runtime timer is floating point. The coefficient values, inequality comparison and stored numerator/denominator are exact integers. These separate roles make the note's exact-arithmetic claim for the tested coefficient comparison accurate.

The saved JSON reports no counterexample in the finite search, seed 3398006, 3,500 trials, and minimum nontrivial relative gap zero at trial 140. It is consistent with the script's no-counterexample output branch. This review does not independently reproduce the run or certify its execution history; no per-trial archive is inferred from the aggregate output. The canonical JSON is the byte-identical preservation of that original reported run.

The note keeps the unread external paper as a source lead and does not use it as a theorem premise. This review also imports no result from that paper. The exact subclasses and the search do not extend the proved five-field-site pressure theorem to a diffuse critical source.

**Final disposition: mathematical subclasses PASS; exact coefficient implementation PASS; canonical archive identity PASS.** The general six-source inequality and the original non-Gaussian conformal-limit problem remain unresolved.
