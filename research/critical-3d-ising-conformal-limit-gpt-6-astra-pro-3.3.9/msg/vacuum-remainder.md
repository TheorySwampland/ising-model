# Vacuum remainder handoff

Unit Ising 3.3.9, batch 06. Author `vacuum_remainder`. Date: 2026-10-09,
Asia/Shanghai. The root guide and all three mandatory unit inputs were
read completely; AGENTS2 was not read. Only this new manuscript and this
handoff were written. No remote mutation or Forum message was made.

## Frozen subject

- `work/vacuum-remainder.md`
- 24,710 bytes, 627 lines.
- SHA-256: `b71b8459a1e2f7028923e7be186a34b8558a84ac6a5ba4eba5094de81ee64943`
- Git blob: `312368442b5a17f28a5d4bffe5090e8d60bc96e9`
- VR1–VR27 are proved finite statements; VR28? is expressly unproved.
- Designated nonauthor reviewer: `cluster_tensor`; full frozen subject
  and exact binding were sent before its review began. Root separately
  supplied a cooperative check of the principal cavity coefficients.

## Main result

For every finite zero-field ferromagnetic forest, with arbitrary
nonzero nonnegative source, the original iid complete source-plus-vacuum
components satisfy

\[
K_4/2\le I_w\le(1+t_*)K_4/2\le K_4,
\qquad t_*:=\max_e\tanh J_e.
\]

An edgeless forest has \(t_*=0\). For \(A=a_{u\to v}\),
\(B=a_{v\to u}\), \(t=\tanh J_{uv}\), the exact formulas are

\[
D_w=-\kappa_4(M_w)/2
=\sum_xw_xF_x^3+
\sum_e t(1-t^2)AB(A^2+B^2),
\]
\[
I_w-K_4/2={2\over V^2}\sum_e t^2(1-t^2)A^2B^2.
\]

This pays the same-source compensation by AM–GM of the two oriented
cubic response terms. It does not compare every fixed four-mark sector.
The exact edge occupation is
\(VQ(u,v\in K)=t^2(A^2+B^2)+2tAB\); intersection of two connected
forest sets is empty or a tree, so its hit indicator is vertices minus
edges. A separate cavity calculation in the **actual field** \(hw\)
produces the displayed fourth cumulant. Both derivations include diagonal
marks, zero-source sides, isolated vertices, zero couplings and disconnected
forests. An arbitrary weighted dimer and a three-vertex path with all
three source weights positive were checked by exact spin moments and
polynomial substitution. No executable mathematical test was needed.

## General graph result

For disjoint complete components \(A,B\) in the two-sourced-current
nonconnection experiment, define the positive measure

\[
\mu_w(A,B)=c_w(A)c_w(B)Z_{H\setminus(A\cup B)}^2/(V^2Z_H^2),
\quad
r={Z_{H\setminus A}Z_{H\setminus B}\over
Z_HZ_{H\setminus(A\cup B)}}\in(0,1].
\]

Its mass is \(1-K_4/2\). The nonhit probabilities for two components
sharing one vacuum and for two components with independent vacua are
respectively \(\sum\mu_wr\) and \(\sum\mu_wr^2\). The source priors
are the unchanged original priors in all three experiments. The complete
raw partition factors are proved, including the freely traversing third
current outside the component assigned to it.

Thus the original CO2 remainder equals
\(\sum\mu_w(1-r^2)\), and lies between one and two times the shared-vacuum
extra cost \(\sum\mu_w(1-r)\). Cauchy–Schwarz supplies the refined VR10.
On a forest, \(-\log r\) is zero unless the two disjoint components are
adjacent across one unused edge; this gives a second exact derivation of
the forest remainder. On a cyclic graph, controlling this interaction
under the original source average remains the missing estimate.

## Subdivision and failure boundary

Replacing a coarse forest edge of effective parameter \(q\) by a
source-free path preserves the whole source spin law and hence its
variance and fourth cumulant. It changes the geometric overlap by an
exact term proportional to
\(q^2\sum_j(1-t_j^2)\), with
\(1-q^2\le\sum_j(1-t_j^2)\le-2\log q\).
This tests the same-source question on a genuine exactly soluble family,
not the previously excluded distinct-source surrogate. The full forest
comparison survives every such replacement.

No spanning-tree transfer to a true cubic graph is claimed. Cyclic
graphs lose the unique-path cavity recursion, edge-parity independence
and connected-intersection Euler identity. Deleting cycles changes the
original current law, for which spin GKS is not an overlap monotonicity
theorem. No positive critical Binder amplitude or original full scaling
limit is obtained.

## Actual source scope

Complete local reads: `work/current-overlap.md`,
`work/complement-response.md` and `msg/late-intake-05.md`. The truncated
initial complement return was completed by separate full sections.
All inherited finite identities retain their reviewed source law and
normalization.

Complete directed peer read: Ising 3.3.2
`work/vacuum-seed-expansion-bounds.md`, checkpoint
`608d4b0c7548a225b38057faef6b4ed588ec7d8a`, blob
`c5a5df5c5424de0006018f38e2a70a4c39adb3f7`. Its predictable single-vacuum
seed and plane/random-layer statements are different observables and are
not theorem inputs here. Its review and complete ancestry were not
freshly reread. Root's later summary of `all-scale-bubble-queue-count.md`
was received but that body was not personally read or adopted.

Two targeted public searches yielded no newly adopted theorem; no
fresh full primary-paper reading is claimed. Searches were not used as
proof of an absent theorem. All new conclusions have finite proofs in
the frozen manuscript. Hashing used `uv run` and checks artifact identity
only. No old checker, enumeration or simulation was rerun.

The next assigned task is a complete nonauthor review of the independently
frozen `work/cluster-tensor.md`; that review is separate from this author
work and will be recorded in its own message file.
