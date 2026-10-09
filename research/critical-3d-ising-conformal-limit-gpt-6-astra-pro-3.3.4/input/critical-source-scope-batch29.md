# DRC actual-critical source scope: fixed deletion, fixed sources and rooted-data TV

2026-10-09 UTC. Ising 3.3.4. Prepared by audit_native at root's request, after the completed DRC and HSA independent reviews and before receiving any successor manuscript. This is a **read-only source-scope memorandum**, not a new theorem, new review vote or contribution to the next manuscript. No frozen DRC/HSA object or repository file was modified.

## 1. Exact source identities and personal reading scope

Repository sources below were checked against the complete fixed tree c7096116896b587e2d19d4882a231cc704618627. Both retain their previously audited blobs; no later main was followed.

| Source | Exact identity | Actual personal reading in this memo |
| --- | --- | --- |
| peer 3.3.1 work/killed-source-critical-passage.md, “KS” | 17637 B /146 LF; blob 4a6364627a0be2342d4c55373f211c8c0470926e; SHA256 02442e4616a29df4418a4bb0e3f8c465c247ae44a659abf51932d4240da0e6eb | Entire LF1–146 freshly reread, including KS1–11 and §§1–7. This is also the unchanged complete source previously read in the DRC independent audit. |
| peer 3.3.1 work/critical-rooted-exhaustion.md | 19603 B /188 LF; blob 80f1efb1dfe6736699dc7748a88baeee593bdf58; SHA256 cb155da3998c6a3e50f5e17fbcbfa2f643a273e580240ce64a0e8b829ecbb8fe | Entire LF1–188 freshly reread, including §§1–7, formulas (1)–(13), complete Theorem 1 and its proof. Earlier numerical/checker references were read as prose only; no checker or unavailable data was used. |
| local next-batch-double-root-source-hit-payment-v2.md | 24945 B /301 LF; blob 3e6d35c08f430da7f0ed970d241b08812f3c5b3d; SHA256 67684253f573babb6315969ecce8a8c1e50b1d43d2a9414447c716937eb57779 | Fresh LF239–265, containing complete §6 and adjoining scope. Prior complete v1 review plus exhaustive reversible v2 diff and corrected passage remain the earlier full independent audit; not counted again. |

The two repository paths share prefix research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/. Their exact local files are under /workspace/scratch/8e5a123ef71e/ising-model/ with that prefix. Local DRC is under /workspace/scratch/8e5a123ef71e/. This memorandum's companion source ledger records the full paths and byte checks.

The critical-rooted note and KS credit ADS, arXiv:1311.1937v3, for the original critical continuity, uniqueness/local-current and no-infinite-current-component inputs. The named ADS theorem statements and related passages were checked by those sources; **this memo does not newly read or independently re-audit the ADS paper**. In particular it does not infer whole-paper review from a local source's citation or earlier PASS status. The primary inputs remain inherited through the explicitly read local proofs.

## 2. Indispensable critical hypotheses

The graph is the nearest-neighbour cubic lattice at the exact finite critical coupling J=beta_c, with t=tanh J in (0,1), obtained from connected finite free boxes. The argument is not asserted for an arbitrary critical model, arbitrary temperature, unspecified boundary state, or a numerical approximation to beta_c.

The established spin input is vanishing critical spontaneous magnetization, equality of the critical free and plus spin states, and the relevant zero long-range-order premise. The credited ADS nonpercolation statement is originally for **free times plus** sourceless currents. The local spin-to-parity Fourier identity and parity-conditioned multiplicities identify the free and plus local current laws when the spin states agree. This supplies **two independent free sourceless currents** with no infinite support component on the present critical lattice. Countability then gives finiteness of all components almost surely.

The fixed finite-source extensions below rely on this particular two-free-current conclusion. They are not obtained from a claim that arbitrary sourced currents satisfy the ADS theorem directly. The sources supply no uniform tail for root radius, cluster volume or number of NS queries.

## 3. Finite deletion: spin tilt and current conditioning are distinct identities

Fix a finite deterministic edge set F after fixing one actual finite prefix. The remaining graph is the full lattice with those edges removed. It can be disconnected. The free spin law on it is the original critical law tilted by
\[
 \exp\!\left[-J\sum_{e=uv\in F}\sigma_u\sigma_v\right]
\]
with its finite positive normalizer. This is a bounded strictly positive local spin density. It identifies the free outer-box limit and its fixed-set correlations. KS explains uniqueness by the inverse local tilt. No bound uniform in |F| is claimed.

For the **integer-current** law DRC uses a separate, exact conditioning argument. Let bold Z_0 denote the sourceless factorial-current partition sum. For one free vacuum current in a finite box,
\[
 P(n_e=0\text{ for all }e\in F)
 =\frac{\mathbf Z_0(G-F)}{\mathbf Z_0(G)}
 =\frac{Z_{\rm spin}(G-F)}{Z_{\rm spin}(G)}
 \ge e^{-J|F|}.
\]
The vertex set is retained, so its spin normalization cancels. For two independent vacuum currents, requiring both to vanish on F has probability at least e^{-2J|F|}. The event concerns **zero integers**, not merely even parity.

In finite volume this conditioning gives exactly the two independent vacuum currents on G-F. Local integer-current convergence and the positive limiting event probability identify the actual conditional infinite law. An event that had probability one—absence of infinite components—retains probability one under this positive-probability conditioning. The argument therefore transfers nonpercolation to each fixed finite-deletion graph, without a monotone coupling of current supports under deletion or exhaustion.

This is absolute continuity of a conditioned vacuum law relative to the original vacuum law on its positive conditioning event. It is not the claim that their full infinite laws are close in total variation, and it does not give a small comparison cost as |F| grows.

## 4. Fixed even sources: the exact meaning of absolute continuity

On the fixed remaining graph H, a finite source set S is feasible precisely when each connected component of H contains an even number of its marks. Repeated physical labels are cancelled modulo two when forming S. In the feasible case choose a finite edge set Gamma within H with boundary S; in a disconnected H choose paths separately in each relevant component. Infeasible S has zero correlation and is not used as a divided probability normalizer.

For a sourceless parity xi define
\[
 T_\Gamma(\xi)=\prod_{e\in\Gamma}t_e^{1-2\xi_e}.
\]
Parity toggling gives, first in containing finite boxes and then in the actual fixed-source limit,
\[
 E_0T_\Gamma=g_H(S)>0,\qquad
 E_S f(\eta)
 =\frac{E_0[T_\Gamma(\xi)f(\xi\triangle\Gamma)]}{g_H(S)}.
\]
The density T_Gamma/g_H(S) is bounded above and below for this fixed finite Gamma. The path witness also gives g_H(S)>=product_Gamma t_e>0. Constants can be exponentially bad in the path size.

Thus the precise source comparison is a **bounded tilt of the sourceless parity followed by the finite toggle pushforward**. Nonempty-source and vacuum parity laws have different prescribed boundaries; one must not state that they are directly mutually absolutely continuous on unchanged configurations. Nor does one obtain the true sourced law by toggling a vacuum sample without its density. The rooted source explicitly gives a finite triangle example guarding against that omission.

For two prescribed finite sources, perform the two tilts independently. Under the two-current support representation,
\[
 {\rm support}(n_1+n_2)
 \ \stackrel{\rm law}=\ 
 \eta_1\cup\eta_2\cup\zeta,
 \qquad \zeta_e\text{ independent Bernoulli}(t_e^2),
\]
where decoration on an already odd edge is irrelevant. This follows because the two even-conditioned integer currents both vanish with probability sech squared J=1-t squared. Multiplicity reconstruction is the genuine parity-conditioned current law, not a bounded direct density between full integer configurations with different boundaries.

Apply the bounded parity tilts to the fixed-deletion double vacuum. They preserve the almost-sure finite-component event. Use the same independent decoration and toggle the finite union of joining paths. In a locally finite graph these changes touch only finitely many originally finite support components and cannot create an infinite one. Therefore every component of the actual fixed-source double-current support is finite almost surely. Its odd subgraph has the same finiteness property.

The proof requires fixed finite sources, fixed finite deleted set and positive feasible normalizers. It gives no uniform control in source diameter, path length, |F|, number of source marks or history depth.

## 5. Which law is actual, and which law is auxiliary

There are several genuine but different measures:

| Measure | What is sampled and conditioned | Scope |
| --- | --- | --- |
| Original NS mu | Original generating marks and sourced-plus-vacuum currents, with the original nominal deterministic policy | This is the actual record law used for deletion-loss and occupation expectations. |
| KS changed-source law | Fixed four marks with sources (ab triangle xy, empty) or (ab,xy), while the algorithm remains driven by the original nominal charges and is killed on an infeasible original branch | A real changed-source experiment, not the original conditional kernel. Its finite lifetime and killed-response identity have their own proof. |
| Proper common-stop Q1 in N/AF/RA | Its stated changed-source initial mark law and original nominal policy, stopped before the target-separating edge or at normal termination | A distinct proper stopped probability. It is not identified with an auxiliary root-cluster law. |
| DRC auxiliary P_D^{uv triangle xy,empty} | At one fixed actual prefix and target, a separately sampled genuine free pair of currents on D=C-e | It supplies a local correlation identity. It is not the conditional law of either exploration current or a target-selected actual NS history. |

Calling the last measure “auxiliary Q” in a successor would require a new explicit definition. The letter Q alone does not identify it with Q1, a killed KS measure, or a response-selected K/m probability. A proof may integrate an auxiliary identity inside the original prefix expectation; it may not silently transfer a probability, tail or expectation between these laws.

For a queried component D, all other components of the full finitely deleted graph factor out. The sources uv triangle xy in D are finite and feasible because D is connected at a nonbridge query. This makes the local auxiliary law well-defined without asserting a relation between its sampled clusters and the actual exploration currents.

## 6. Rooted-data TV, its integer extension and the exterior law

The rooted theorem concerns a fixed finite set of seeds and fixed finite optional connector set. The limiting complete clusters touching those seeds are finite almost surely. The space of finite labelled rooted graphs on a fixed countable lattice is countable. For a fixed possible finite outcome, specifying its internal labels and zero crossing boundary labels is a cylinder event. Atom probabilities converge by local parity convergence; the limiting atom probabilities sum to one. This implies total-variation convergence on the **rooted-data space**.

DRC extends the same reasoning to the finitely many integer current counts retained with complete u/v clusters. Every fixed integer-labelled datum is still a finite cylinder. Local integer probabilities follow from the local parity law and parity-conditioned multiplicities. Arbitrarily large integers cause no problem: the complete finite data space remains countable and its limiting law has total mass one.

This is not total-variation convergence of the laws of the entire infinite current configurations. It is not convergence uniform over a growing seed set or an expanding observation region. It also does not by itself identify an expectation of an unbounded functional: one still needs boundedness or a separately proved integrability argument.

For the TV argument DRC defines the root datum even when u and v are connected, duplicating their common cluster if necessary. The exterior **double-vacuum** assertion is more restricted: it is used only on E={u not connected to v} and at a datum of positive limiting mass. On E the two complete clusters contain all four formal root occurrences, hence all auxiliary sources. Their crossing currents are zero, and finite current factorization gives an exterior pair of independent vacuum currents on D minus U.

Off E, other target sources may lie outside the common u/v cluster. There is no general exterior double-vacuum statement there. DRC's unique v2 insertion makes this restriction explicit, and all adopted integrands are zero off E. No conditional law on a zero-mass datum is used.

For fixed positive-mass E-data the removed set U is finite. D minus U can be treated by finitely many further local edge deletions, with isolated removed vertices harmless for exterior observables. Its fixed exterior correlations converge, including zeros forced by component parity. DRC's interior auxiliary integrands are bounded by one before their fixed-prefix prefactors. Root-data TV plus these datumwise correlation limits therefore passes those auxiliary identities.

## 7. Allowed limit order and what remains unavailable

The valid order is: fix the actual finite prefix and finite marks; identify its finite-deletion graph; construct the actual fixed-source auxiliary law and rooted datum; obtain the local identity; then integrate directly over the original critical record and the summable full Gaussian source at one fixed real width.

For the final positive occupation estimates, Tonelli and the existing ordinary loss budget are used on those actual laws. Neither DRC nor HSA asserts convergence of the complete unbounded unsigned amplitude from finite boxes. The KS killed-response tail is a separate proved device for its own response/drift expectation, not a universal uniform-integrability theorem for arbitrary successor observables.

In particular, these inputs do not pay a growing-source cluster-radius moment, an inverse source correlation under a cost-biased record law, a finite expected NS lifetime, a uniform comparison between exterior and original source ratios, or a necessary macroscopic hit-event frequency. The subsequent manuscript must supply its own argument for any such conclusion.

**Disposition:** the existing DRC v2 critical construction has the stated fixed-prefix support. No new defect in it or HSA was found. This memo records the precise source and law boundaries for a future independent audit; it contributes no successor derivation and makes no additional independent-review claim.
